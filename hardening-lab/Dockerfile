
# Stage 1: Build the application
FROM node:24-alpine AS builder

WORKDIR /app

COPY package.json ./

# No external dependencies are required for this training app
COPY server.js ./

# Stage 2: Create the production runtime
FROM node:24-alpine AS runtime

WORKDIR /app

# Create a dedicated non-root user and group
RUN addgroup -S appgroup && adduser -S appuser -G appgroup

# Copy only application files from the builder stage
COPY --from=builder --chown=appuser:appgroup /app/package.json ./
COPY --from=builder --chown=appuser:appgroup /app/server.js ./

# Run the application as a non-root user
USER appuser

ENV NODE_ENV=production
ENV PORT=3000

EXPOSE 3000

# Check whether the application is responding
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD node -e "require('http').get('http://127.0.0.1:3000/health', r => process.exit(r.statusCode === 200 ? 0 : 1)).on('error', () => process.exit(1))"

CMD ["node", "server.js"]

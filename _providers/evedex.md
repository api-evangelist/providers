---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 282
  human_in_the_loop: 11
  name: EVEDEX Agentic Access
  operation_count: 551
  slug: evedex-agentic-access
  summary_line: 551 operations · 282 acting · 11 human-in-the-loop
api_count: 11
apis:
- description: The GitBook developer portal and agent-native documentation surface. Every page is retrievable as markdown by appending .md, llms.txt indexes the full corpus, and GitBook exposes an ask= query paramet
  name: EVEDEX Documentation & Agent Surface
  slug: evedex-documentation-agent-surface
- description: Real-time exchange events over WebSocket, brokered by Centrifugo with JWT channel access rights and epoch-based state recovery. Seventeen documented channels cover heartbeat, matcher state, instrument
  name: EVEDEX Async API (Centrifugo)
  slug: evedex-async-api-centrifugo
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The ACL API from EVEDEX — 3 operation(s) for acl.
  name: EVEDEX ACL API
  slug: evedex-acl-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 3
  description: The AI Strategy API from EVEDEX — 5 operation(s) for ai strategy.
  name: EVEDEX AI Strategy API
  slug: evedex-ai-strategy-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Aml API from EVEDEX — 3 operation(s) for aml.
  name: EVEDEX Aml API
  slug: evedex-aml-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Article API from EVEDEX — 2 operation(s) for article.
  name: EVEDEX Article API
  slug: evedex-article-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from EVEDEX — 11 operation(s) for auth.
  name: EVEDEX Auth API
  slug: evedex-auth-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: contract
  description: The Badge API from EVEDEX — 10 operation(s) for badge.
  name: EVEDEX Badge API
  slug: evedex-badge-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Bill API from EVEDEX — 5 operation(s) for bill.
  name: EVEDEX Bill API
  slug: evedex-bill-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Blocked API from EVEDEX — 3 operation(s) for blocked.
  name: EVEDEX Blocked API
  slug: evedex-blocked-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Bot API from EVEDEX — 6 operation(s) for bot.
  name: EVEDEX Bot API
  slug: evedex-bot-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Cashback API from EVEDEX — 2 operation(s) for cashback.
  name: EVEDEX Cashback API
  slug: evedex-cashback-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Centrifugo API from EVEDEX — 1 operation(s) for centrifugo.
  name: EVEDEX Centrifugo API
  slug: evedex-centrifugo-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Challenges API from EVEDEX — 10 operation(s) for challenges.
  name: EVEDEX Challenges API
  slug: evedex-challenges-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Checkout API from EVEDEX — 1 operation(s) for checkout.
  name: EVEDEX Checkout API
  slug: evedex-checkout-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Claim stop list API from EVEDEX — 1 operation(s) for claim stop list.
  name: EVEDEX Claim stop list API
  slug: evedex-claim-stop-list-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Coin API from EVEDEX — 2 operation(s) for coin.
  name: EVEDEX Coin API
  slug: evedex-coin-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Collectable API from EVEDEX — 5 operation(s) for collectable.
  name: EVEDEX Collectable API
  slug: evedex-collectable-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Comment API from EVEDEX — 2 operation(s) for comment.
  name: EVEDEX Comment API
  slug: evedex-comment-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Competition Templates API from EVEDEX — 3 operation(s) for competition templates.
  name: EVEDEX Competition Templates API
  slug: evedex-competition-templates-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Competitions API from EVEDEX — 8 operation(s) for competitions.
  name: EVEDEX Competitions API
  slug: evedex-competitions-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Course API from EVEDEX — 10 operation(s) for course.
  name: EVEDEX Course API
  slug: evedex-course-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The CuratorCourse API from EVEDEX — 2 operation(s) for curatorcourse.
  name: EVEDEX Curator Course API
  slug: evedex-curatorcourse-api
- baseURL: https://market-data-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DailyStatistics API from EVEDEX — 1 operation(s) for dailystatistics.
  name: EVEDEX Daily Statistics API
  slug: evedex-dailystatistics-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The DailyTask API from EVEDEX — 3 operation(s) for dailytask.
  name: EVEDEX Daily Task API
  slug: evedex-dailytask-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Deposit API from EVEDEX — 1 operation(s) for deposit.
  name: EVEDEX Deposit API
  slug: evedex-deposit-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Deposit Bonus API from EVEDEX — 4 operation(s) for deposit bonus.
  name: EVEDEX Deposit Bonus API
  slug: evedex-deposit-bonus-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Dev API from EVEDEX — 10 operation(s) for dev.
  name: EVEDEX Dev API
  slug: evedex-dev-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Discord API from EVEDEX — 3 operation(s) for discord.
  name: EVEDEX Discord API
  slug: evedex-discord-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Distribution API from EVEDEX — 5 operation(s) for distribution.
  name: EVEDEX Distribution API
  slug: evedex-distribution-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Event API from EVEDEX — 3 operation(s) for event.
  name: EVEDEX Event API
  slug: evedex-event-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Exchange API from EVEDEX — 5 operation(s) for exchange.
  name: EVEDEX Exchange API
  slug: evedex-exchange-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The External API from EVEDEX — 3 operation(s) for external.
  name: EVEDEX External API
  slug: evedex-external-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The File API from EVEDEX — 10 operation(s) for file.
  name: EVEDEX File API
  slug: evedex-file-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Funded Account API from EVEDEX — 3 operation(s) for funded account.
  name: EVEDEX Funded Account API
  slug: evedex-funded-account-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The GrandContest API from EVEDEX — 7 operation(s) for grandcontest.
  name: EVEDEX Grand Contest API
  slug: evedex-grandcontest-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Hedging API from EVEDEX — 2 operation(s) for hedging.
  name: EVEDEX Hedging API
  slug: evedex-hedging-api
- baseURL: https://market-data-api.evedex.com
  baseurl_source: declared
  description: The History API from EVEDEX — 5 operation(s) for history.
  name: EVEDEX History API
  slug: evedex-history-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Homework API from EVEDEX — 2 operation(s) for homework.
  name: EVEDEX Homework API
  slug: evedex-homework-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Invitation API from EVEDEX — 1 operation(s) for invitation.
  name: EVEDEX Invitation API
  slug: evedex-invitation-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Journal API from EVEDEX — 1 operation(s) for journal.
  name: EVEDEX Journal API
  slug: evedex-journal-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Leaderboard API from EVEDEX — 7 operation(s) for leaderboard.
  name: EVEDEX Leaderboard API
  slug: evedex-leaderboard-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The League API from EVEDEX — 1 operation(s) for league.
  name: EVEDEX League API
  slug: evedex-league-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Lesson API from EVEDEX — 2 operation(s) for lesson.
  name: EVEDEX Lesson API
  slug: evedex-lesson-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Link API from EVEDEX — 7 operation(s) for link.
  name: EVEDEX Link API
  slug: evedex-link-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Liquidation API from EVEDEX — 1 operation(s) for liquidation.
  name: EVEDEX Liquidation API
  slug: evedex-liquidation-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Lucky Shot API from EVEDEX — 8 operation(s) for lucky shot.
  name: EVEDEX Lucky Shot API
  slug: evedex-lucky-shot-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Mail API from EVEDEX — 1 operation(s) for mail.
  name: EVEDEX Mail API
  slug: evedex-mail-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Market API from EVEDEX — 9 operation(s) for market.
  name: EVEDEX Market API
  slug: evedex-market-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Material API from EVEDEX — 2 operation(s) for material.
  name: EVEDEX Material API
  slug: evedex-material-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Message API from EVEDEX — 4 operation(s) for message.
  name: EVEDEX Message API
  slug: evedex-message-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Module API from EVEDEX — 2 operation(s) for module.
  name: EVEDEX Module API
  slug: evedex-module-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Newcomer API from EVEDEX — 2 operation(s) for newcomer.
  name: EVEDEX Newcomer API
  slug: evedex-newcomer-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Notification API from EVEDEX — 1 operation(s) for notification.
  name: EVEDEX Notification API
  slug: evedex-notification-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Notifications API from EVEDEX — 6 operation(s) for notifications.
  name: EVEDEX Notifications API
  slug: evedex-notifications-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Order API from EVEDEX — 15 operation(s) for order.
  name: EVEDEX Order API
  slug: evedex-order-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Paysystem API from EVEDEX — 1 operation(s) for paysystem.
  name: EVEDEX Paysystem API
  slug: evedex-paysystem-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Podium API from EVEDEX — 4 operation(s) for podium.
  name: EVEDEX Podium API
  slug: evedex-podium-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Points API from EVEDEX — 4 operation(s) for points.
  name: EVEDEX Points API
  slug: evedex-points-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Position API from EVEDEX — 4 operation(s) for position.
  name: EVEDEX Position API
  slug: evedex-position-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Product API from EVEDEX — 3 operation(s) for product.
  name: EVEDEX Product API
  slug: evedex-product-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Public profile API from EVEDEX — 2 operation(s) for public profile.
  name: EVEDEX Public profile API
  slug: evedex-public-profile-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Push API from EVEDEX — 1 operation(s) for push.
  name: EVEDEX Push API
  slug: evedex-push-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Quest API from EVEDEX — 4 operation(s) for quest.
  name: EVEDEX Quest API
  slug: evedex-quest-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Question API from EVEDEX — 2 operation(s) for question.
  name: EVEDEX Question API
  slug: evedex-question-api
- baseURL: https://game-api.evedex.com
  baseurl_source: contract
  description: The Redirect API from EVEDEX — 6 operation(s) for redirect.
  name: EVEDEX Redirect API
  slug: evedex-redirect-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Referral API from EVEDEX — 1 operation(s) for referral.
  name: EVEDEX Referral API
  slug: evedex-referral-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The ReferralCompetition API from EVEDEX — 1 operation(s) for referralcompetition.
  name: EVEDEX Referral Competition API
  slug: evedex-referralcompetition-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Refund API from EVEDEX — 1 operation(s) for refund.
  name: EVEDEX Refund API
  slug: evedex-refund-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Registration request API from EVEDEX — 3 operation(s) for registration request.
  name: EVEDEX Registration request API
  slug: evedex-registration-request-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Reward API from EVEDEX — 8 operation(s) for reward.
  name: EVEDEX Reward API
  slug: evedex-reward-api
- baseURL: https://bridge-middleware-api.evedex.com
  baseurl_source: declared
  description: The Rhino API from EVEDEX — 2 operation(s) for rhino.
  name: EVEDEX Rhino API
  slug: evedex-rhino-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Service API from EVEDEX — 2 operation(s) for service.
  name: EVEDEX Service API
  slug: evedex-service-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Session API from EVEDEX — 5 operation(s) for session.
  name: EVEDEX Session API
  slug: evedex-session-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The ShareContent API from EVEDEX — 2 operation(s) for sharecontent.
  name: EVEDEX Share Content API
  slug: evedex-sharecontent-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Simulator API from EVEDEX — 2 operation(s) for simulator.
  name: EVEDEX Simulator API
  slug: evedex-simulator-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Skill API from EVEDEX — 6 operation(s) for skill.
  name: EVEDEX Skill API
  slug: evedex-skill-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The SmartAccount API from EVEDEX — 2 operation(s) for smartaccount.
  name: EVEDEX Smart Account API
  slug: evedex-smartaccount-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Statistics API from EVEDEX — 6 operation(s) for statistics.
  name: EVEDEX Statistics API
  slug: evedex-statistics-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Statistics details API from EVEDEX — 2 operation(s) for statistics details.
  name: EVEDEX Statistics details API
  slug: evedex-statistics-details-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Statistics List API from EVEDEX — 3 operation(s) for statistics list.
  name: EVEDEX Statistics List API
  slug: evedex-statistics-list-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: declared
  description: The Strategy API from EVEDEX — 4 operation(s) for strategy.
  name: EVEDEX Strategy API
  slug: evedex-strategy-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Subscription API from EVEDEX — 4 operation(s) for subscription.
  name: EVEDEX Subscription API
  slug: evedex-subscription-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Subtitle API from EVEDEX — 2 operation(s) for subtitle.
  name: EVEDEX Subtitle API
  slug: evedex-subtitle-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The System API from EVEDEX — 2 operation(s) for system.
  name: EVEDEX System API
  slug: evedex-system-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The Tag API from EVEDEX — 5 operation(s) for tag.
  name: EVEDEX Tag API
  slug: evedex-tag-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Tariff API from EVEDEX — 4 operation(s) for tariff.
  name: EVEDEX Tariff API
  slug: evedex-tariff-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Telegram API from EVEDEX — 5 operation(s) for telegram.
  name: EVEDEX Telegram API
  slug: evedex-telegram-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Template API from EVEDEX — 2 operation(s) for template.
  name: EVEDEX Template API
  slug: evedex-template-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The TpSl API from EVEDEX — 3 operation(s) for tpsl.
  name: EVEDEX Tp Sl API
  slug: evedex-tpsl-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Trade signal API from EVEDEX — 2 operation(s) for trade signal.
  name: EVEDEX Trade signal API
  slug: evedex-trade-signal-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Trading Platform API from EVEDEX — 5 operation(s) for trading platform.
  name: EVEDEX Trading Platform API
  slug: evedex-trading-platform-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The TradingCompetition API from EVEDEX — 1 operation(s) for tradingcompetition.
  name: EVEDEX Trading Competition API
  slug: evedex-tradingcompetition-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The TradingVolume API from EVEDEX — 1 operation(s) for tradingvolume.
  name: EVEDEX Trading Volume API
  slug: evedex-tradingvolume-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: contract
  description: The Transfer API from EVEDEX — 8 operation(s) for transfer.
  name: EVEDEX Transfer API
  slug: evedex-transfer-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The User API from EVEDEX — 74 operation(s) for user.
  name: EVEDEX User API
  slug: evedex-user-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The UserImage API from EVEDEX — 1 operation(s) for userimage.
  name: EVEDEX User Image API
  slug: evedex-userimage-api
- baseURL: https://bridge-middleware-api.evedex.com
  baseurl_source: declared
  description: The Wallet API from EVEDEX — 1 operation(s) for wallet.
  name: EVEDEX Wallet API
  slug: evedex-wallet-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: contract
  description: The Webhook API from EVEDEX — 3 operation(s) for webhook.
  name: EVEDEX Webhook API
  slug: evedex-webhook-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Winner API from EVEDEX — 1 operation(s) for winner.
  name: EVEDEX Winner API
  slug: evedex-winner-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Withdraw API from EVEDEX — 3 operation(s) for withdraw.
  name: EVEDEX Withdraw API
  slug: evedex-withdraw-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Yield API from EVEDEX — 2 operation(s) for yield.
  name: EVEDEX Yield API
  slug: evedex-yield-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Oauth API from EVEDEX — 5 operation(s) for oauth.
  name: EVEDEX OAUTH API
  slug: evedex-oauth-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The API Key API from EVEDEX — 3 operation(s) for api key.
  name: EVEDEX API Key API
  slug: evedex-api-key-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Mobile App API from EVEDEX — 9 operation(s) for mobile app.
  name: EVEDEX Mobile App API
  slug: evedex-mobile-app-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Payment Service API from EVEDEX — 1 operation(s) for payment service.
  name: EVEDEX Payment Service API
  slug: evedex-payment-service-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Promo Codes API from EVEDEX — 4 operation(s) for promo codes.
  name: EVEDEX Promo Codes API
  slug: evedex-promo-codes-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Short Link API from EVEDEX — 3 operation(s) for short link.
  name: EVEDEX Short Link API
  slug: evedex-short-link-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Sub Account API from EVEDEX — 7 operation(s) for sub account.
  name: EVEDEX Sub Account API
  slug: evedex-sub-account-api
artifact_total: 122
asyncapis:
- description: ''
  name: Evedex Centrifugo Events
  slug: evedex-centrifugo-events
common:
- group: other
  href: https://artifacts.apis.io/evedex/capabilities/evedex-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/evedex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-market-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-market-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-referral-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-referral-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-notifications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-notifications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-academy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-academy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-game-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-game-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-billing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-bridge-middleware-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-bridge-middleware-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-ai-strategies-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-ai-strategies-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-backoffice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-backoffice-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evedex.com/developers/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evedex.com/developers/developers
- group: docs
  title: ''
  type: APIReference
  url: https://swagger.evedex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evedex.com/developers/developers/toolkit
- group: operate
  title: ''
  type: Support
  url: https://help.evedex.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.evedex.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evedex-official
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.evedex.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.evedex.com/key-features-and-components/trading-platform-and-matching-engine/trading-fees
- group: start
  title: ''
  type: SignUp
  url: https://exchange.evedex.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.evedex.com/legal/global/terms-of-use-global
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.evedex.com/legal/global/privacy-policy-global
- group: company
  title: ''
  type: Website
  url: https://evedex.com/
- group: auth
  href: https://artifacts.apis.io/evedex/authentication/evedex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evedex-authentication.yml
- group: agent
  href: https://artifacts.apis.io/evedex/agentic-access/evedex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evedex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evedex/security/evedex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evedex-domain-security.yml
- group: build
  href: https://artifacts.apis.io/evedex/packages/evedex-packages.yml
  title: ''
  type: Packages
  url: packages/evedex-packages.yml
- group: build
  href: https://artifacts.apis.io/evedex/packages/evedex-packages.yml
  title: ''
  type: SDKs
  url: packages/evedex-packages.yml
- group: agent
  href: https://artifacts.apis.io/evedex/llms/evedex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evedex-llms.txt
- group: agent
  href: https://artifacts.apis.io/evedex/mcp/evedex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evedex-mcp.yml
- group: design
  href: https://artifacts.apis.io/evedex/conventions/evedex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evedex-conventions.yml
- group: design
  href: https://artifacts.apis.io/evedex/errors/evedex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evedex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evedex/lifecycle/evedex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evedex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evedex.com/
- group: design
  href: https://artifacts.apis.io/evedex/conformance/evedex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evedex-conformance.yml
- group: design
  href: https://artifacts.apis.io/evedex/data-model/evedex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evedex-data-model.yml
- group: start
  href: https://artifacts.apis.io/evedex/sandbox/evedex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evedex-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/evedex/rate-limits/evedex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evedex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/plans/evedex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evedex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evedex/asyncapi/evedex-centrifugo-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/evedex-centrifugo-events.yml
- group: agent
  href: https://artifacts.apis.io/evedex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/terms/evedex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evedex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evedex/privacy/evedex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evedex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evedex/eligibility/evedex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evedex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evedex/ai-preferences/evedex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evedex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/data-license/evedex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evedex-data-license.yml
created: '2026-08-26'
description: EVEDEX is a hybrid decentralized perpetual-futures exchange built on Arbitrum (Layer 3) that pairs an off-chain order book and matching engine with on-chain settlement and full self-custody, so users trade at centralized-exchange latency without surrendering their keys. Its public developer program spans eleven live OpenAPI 3.1.0 services totalling 557 operations — Auth, Exchange, Market Data, Referral/Affiliate, Notifications, Academy, Game, Billing, Bridge Middleware, AI Strategies and Backoffice — all published from a single Swagger UI at swagger.evedex.com. Authentication is either an X-API-Key issued from the exchange UI or a short-lived JWT minted through EIP-4361 Sign-In with Ethereum, and every write that moves value (order creation, replacement, position closure, withdrawal) additionally requires an EIP-712 typed-data signature from the user's own wallet. Asynchronous state is delivered over seventeen documented Centrifugo WebSocket channels using a snapshot-plus-updates
  consistency pattern. EVEDEX ships an official TypeScript SDK (@evedex/exchange-bot-sdk) with separate demo and production containers, and publishes agent-native documentation via llms.txt and per-page markdown with a GitBook ask-parameter query interface.
finops:
- has_sources: true
  method: derived
  name: EVEDEX Finops
  primary_unit: ''
  service_category: ''
  slug: evedex-finops
  template: true
image: https://static.evedex.com/images/opengraph/exchange.png
layout: provider
modified: '2026-09-17'
name: EVEDEX
nav: Providers
network: true
overview: 'EVEDEX publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 109 APIs, including ACL API, AI Strategy API, Aml API, and 106 more. Tagged areas include Cryptocurrency Exchange, DeFi, Decentralized Exchange, Derivatives, and Perpetual Futures.


  The EVEDEX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EVEDEX''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: EVEDEX Plans Pricing
  plan_count: 3
  slug: evedex-plans-pricing
- name: EVEDEX Price Estimates
  plan_count: 0
  slug: evedex-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: EVEDEX Rate Limits
  slug: evedex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: EVEDEX API Rules
  rule_count: 49
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 12
  slug: evedex-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 20.6
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.59
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 52.9
    developer_ergonomics: 73.2
    discoverability: 78.6
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.8
      derived: 0
      marker_coverage: 1.9
      total: 107
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evedex/evedex-2026-09-02T145428.png
security:
- kind: authentication
  name: EVEDEX Authentication
  slug: evedex-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: EVEDEX Domain Security
  slug: evedex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate to EVEDEX with Sign-In with Ethereum
  slug: evedex-authenticate-siwe
- name: Manage an EVEDEX position
  slug: evedex-manage-position
- name: Place and cancel an EVEDEX order safely
  slug: evedex-place-and-cancel-order
- name: Read EVEDEX market data without credentials
  slug: evedex-read-market-data
slug: evedex
tags:
- Cryptocurrency Exchange
- DeFi
- Decentralized Exchange
- Derivatives
- Perpetual Futures
- Trading
- Market Data
- Blockchain
- Web3
- Arbitrum layer3
- Fintech
website: https://evedex.com/
---

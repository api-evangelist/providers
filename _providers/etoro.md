---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 3
  name: eToro Agentic Access
  operation_count: 192
  slug: etoro-agentic-access
  summary_line: 192 operations · 89 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Provides REST endpoints for executing and managing trades on eToro for both real and demo (paper trading) accounts. Supports creating market and limit orders, canceling pending orders, closing open po
  name: eToro Trading API
  slug: trading-api
- description: Provides REST and WebSocket access to real-time and historical market data for all asset classes available on eToro including stocks, cryptocurrencies, ETFs, commodities, currencies, and indices. REST
  name: eToro Market Data API
  slug: market-data-api
- description: Provides REST endpoints for accessing account-level financial data including aggregated balances across all account types, cash account details, and paginated transaction history. Supports creating an
  name: eToro Portfolio and Account API
  slug: portfolio-account-api
- description: Provides REST endpoints for accessing eToro's social trading layer. Supports reading and writing to personalized, news, and instrument-specific feeds, posting comments, toggling likes, and querying pu
  name: eToro Social and Discovery API
  slug: social-discovery-api
- description: Provides REST endpoints for programmatically creating, retrieving, and managing custom instrument watchlists on eToro. Supports adding and removing instruments from watchlists and managing both privat
  name: eToro Watchlists API
  slug: watchlists-api
- description: 'Provides REST endpoints for creating, listing, and deleting price threshold alerts on eToro instruments. Enables programmatic configuration of price notifications so that applications can be notified '
  name: eToro Price Alerts API
  slug: price-alerts-api
- description: Provides v2 REST endpoints for creating and managing AI-managed agent portfolios on eToro. Supports portfolio creation with named scopes, retrieval of all agent portfolios belonging to the authenticat
  name: eToro Agent Portfolios API
  slug: agent-portfolios-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Agent Portfolios API from eToro — 8 operation(s) for agent portfolios.
  name: eToro Agent Portfolios API
  slug: etoro-agent-portfolios-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Balances API from eToro — 6 operation(s) for balances.
  name: eToro Balances API
  slug: etoro-balances-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Cash Accounts API from eToro — 5 operation(s) for cash accounts.
  name: eToro Cash Accounts API
  slug: etoro-cash-accounts-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Clubs API from eToro — 1 operation(s) for clubs.
  name: eToro Clubs API
  slug: etoro-clubs-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Identity API from eToro — 1 operation(s) for identity.
  name: eToro Identity API
  slug: etoro-identity-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Market Data API from eToro — 8 operation(s) for market data.
  name: eToro Market Data API
  slug: etoro-market-data-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Notifications API from eToro — 1 operation(s) for notifications.
  name: eToro Notifications API
  slug: etoro-notifications-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The PI Data API from eToro — 1 operation(s) for pi data.
  name: eToro PI Data API
  slug: etoro-pi-data-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Price Alerts API from eToro — 2 operation(s) for price alerts.
  name: eToro Price Alerts API
  slug: etoro-price-alerts-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Trading - Demo API from eToro — 18 operation(s) for trading - demo.
  name: eToro Trading - Demo API
  slug: etoro-trading-demo-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Trading - Real API from eToro — 18 operation(s) for trading - real.
  name: eToro Trading - Real API
  slug: etoro-trading-real-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Users Info API from eToro — 6 operation(s) for users info.
  name: eToro Users Info API
  slug: etoro-users-info-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Watchlists API from eToro — 12 operation(s) for watchlists.
  name: eToro Watchlists API
  slug: etoro-watchlists-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The App Data API from eToro — 1 operation(s) for app data.
  name: eToro App Data API
  slug: etoro-app-data-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Copy Trading API from eToro — 4 operation(s) for copy trading.
  name: eToro Copy Trading API
  slug: etoro-copy-trading-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Copy Trading - Demo API from eToro — 4 operation(s) for copy trading - demo.
  name: eToro Copy Trading - Demo API
  slug: etoro-copy-trading-demo-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Data API from eToro — 4 operation(s) for data.
  name: eToro Data API
  slug: etoro-data-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The PortfolioSearch API from eToro — 1 operation(s) for portfoliosearch.
  name: eToro Portfolio Search API
  slug: etoro-portfoliosearch-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Rankings API from eToro — 7 operation(s) for rankings.
  name: eToro Rankings API
  slug: etoro-rankings-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Social Feeds API from eToro — 24 operation(s) for social feeds.
  name: eToro Social Feeds API
  slug: etoro-social-feeds-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The SSO - Applications API from eToro — 3 operation(s) for sso - applications.
  name: eToro SSO - Applications API
  slug: etoro-sso-applications-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The SSO - Scopes API from eToro — 1 operation(s) for sso - scopes.
  name: eToro SSO - Scopes API
  slug: etoro-sso-scopes-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Sub-Accounts - eToro Trading API from eToro — 4 operation(s) for sub-accounts - etoro trading.
  name: eToro Sub-Accounts - eToro Trading API
  slug: etoro-sub-accounts-etoro-trading-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Top Assets API from eToro — 1 operation(s) for top assets.
  name: eToro Top Assets API
  slug: etoro-top-assets-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The Transfer API from eToro — 7 operation(s) for transfer.
  name: eToro Transfer API
  slug: etoro-transfer-api
- baseURL: https://public-api.etoro.com/api/v1
  baseurl_source: declared
  description: The User Stats API from eToro — 4 operation(s) for user stats.
  name: eToro User Stats API
  slug: etoro-user-stats-api
- baseURL: https://public-api.etoro.com
  baseurl_source: declared
  description: The Subaccounts API from eToro — 1 operation(s) for subaccounts.
  name: eToro Subaccounts API
  slug: etoro-subaccounts-api
artifact_total: 484
collections:
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios API
  slug: open-etoro-agent-portfolios-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Asset Explorer API
  slug: open-etoro-asset-explorer-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Attachments API
  slug: open-etoro-attachments-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Balances API
  slug: open-etoro-balances-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Cash Accounts API
  slug: open-etoro-cash-accounts-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Clubs API
  slug: open-etoro-clubs-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Comments and Replies API
  slug: open-etoro-comments-and-replies-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Comments API
  slug: open-etoro-comments-api
- collection_type: open
  name: eToro Public API operations Agent Portfolios Deprecated API
  slug: open-etoro-deprecated-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Feeds API
  slug: open-etoro-feeds-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Identity API
  slug: open-etoro-identity-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Likes API
  slug: open-etoro-likes-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Market Data API
  slug: open-etoro-market-data-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Notifications API
  slug: open-etoro-notifications-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios PI Data API
  slug: open-etoro-pi-data-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Posts API
  slug: open-etoro-posts-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Price Alerts API
  slug: open-etoro-price-alerts-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Trading - Demo API
  slug: open-etoro-trading-demo-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Trading - Real API
  slug: open-etoro-trading-real-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Users Info API
  slug: open-etoro-users-info-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Users Stats API
  slug: open-etoro-users-stats-api
- collection_type: open
  name: Deprecated eToro Public API operations Agent Portfolios Watchlists API
  slug: open-etoro-watchlists-api
common:
- group: operate
  href: https://artifacts.apis.io/etoro/rate-limits/etoro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/etoro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/etoro/rules/etoro-rules.yml
  title: ''
  type: Spectral
  url: rules/etoro-rules.yml
- group: design
  href: https://artifacts.apis.io/etoro/rules/etoro-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/etoro-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/etoro/json-ld/etoro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/etoro-context.jsonld
- group: design
  href: https://artifacts.apis.io/etoro/vocabulary/etoro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/etoro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/etoro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/etoro/data-model/etoro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/etoro-data-model.yml
- group: auth
  href: https://artifacts.apis.io/etoro/authentication/etoro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etoro-authentication.yml
- group: design
  href: https://artifacts.apis.io/etoro/errors/etoro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/etoro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/etoro/conformance/etoro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/etoro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/etoro/llms/etoro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/etoro-llms.txt
- group: other
  href: https://artifacts.apis.io/etoro/a2a/etoro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/etoro-a2a.yml
- group: agent
  href: https://artifacts.apis.io/etoro/well-known/etoro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/etoro-well-known.yml
- group: other
  href: https://artifacts.apis.io/etoro/hosts/etoro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etoro-hosts.yml
- group: build
  href: https://artifacts.apis.io/etoro/integrations/etoro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/etoro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/etoro/vendors/etoro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/etoro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.etoro.com/customer-service/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.etoro.com/s/?language=en_GB
- group: start
  title: ''
  type: Login
  url: https://www.etoro.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.etoro.com/about/team/
- group: docs
  title: ''
  type: APIReference
  url: https://api-portal.etoro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eToro
- group: auth
  href: https://artifacts.apis.io/etoro/scopes/etoro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/etoro-scopes.yml
- group: other
  href: https://artifacts.apis.io/etoro/capabilities/etoro-capability-edges.yml
  title: eToro Business Capability Map
  type: CapabilityMap
  url: capabilities/etoro-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.etoro.com/
- group: agent
  href: https://artifacts.apis.io/etoro/agentic-access/etoro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etoro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/etoro/security/etoro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etoro-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://builders.etoro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-portal.etoro.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://builders.etoro.com/learn/getting-started-with-etoro-api-v2
- group: operate
  title: ''
  type: RateLimits
  url: https://builders.etoro.com/learn/rate-limits-and-429-handling
- group: commercial
  href: https://artifacts.apis.io/etoro/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/etoro/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/etoro/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://builders.etoro.com/tools/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://api-portal.etoro.com/mcp
- group: docs
  href: https://artifacts.apis.io/etoro/openapi/_original/deprecated-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/deprecated-openapi.json
- group: design
  href: https://artifacts.apis.io/etoro/json-ld/jsonld.json
  title: ''
  type: JSONLD
  url: json-ld/jsonld.json
- group: design
  href: https://artifacts.apis.io/etoro/vocabulary/vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/vocabulary.json
- group: company
  title: ''
  type: Blog
  url: https://www.etoro.com/blog/feed/
created: '2026-06-13'
description: eToro is a leading social trading and multi-asset investment platform enabling individuals to trade and invest in stocks, cryptocurrencies, ETFs, commodities, currencies, and indices. The eToro Public API (available via the eToro Builders program) exposes REST endpoints and WebSocket streams for trading execution, real-time market data, portfolio and account management, watchlists, social feed interactions, price alerts, and AI-managed agent portfolios. Authentication uses API key headers (x-api-key and x-user-key) obtained from the eToro API Portal. The API is currently in early access and free for eligible verified eToro account holders.
examples:
- key_count: 5
  name: Cancelcloseorder Response 200
  slug: cancelCloseOrder-response-200
- key_count: 5
  name: Cancelcloseorderdemo Response 200
  slug: cancelCloseOrderDemo-response-200
- key_count: 5
  name: Canceldemoorder Response 200
  slug: cancelDemoOrder-response-200
- key_count: 5
  name: Cancellimitorder Response 200
  slug: cancelLimitOrder-response-200
- key_count: 5
  name: Cancellimitorderdemo Response 200
  slug: cancelLimitOrderDemo-response-200
- key_count: 5
  name: Cancelopenmarketorder Response 200
  slug: cancelOpenMarketOrder-response-200
- key_count: 5
  name: Cancelopenmarketorderdemo Response 200
  slug: cancelOpenMarketOrderDemo-response-200
- key_count: 5
  name: Cancelrealorder Response 200
  slug: cancelRealOrder-response-200
- key_count: 5
  name: Closepositionbymarketrate Response 200
  slug: closePositionByMarketRate-response-200
- key_count: 5
  name: Closepositionbymarketratedemo Response 200
  slug: closePositionByMarketRateDemo-response-200
- key_count: 4
  name: Createacommentonapost Request
  slug: createACommentOnAPost-request
- key_count: 4
  name: Createapricealert Request
  slug: createAPriceAlert-request
- key_count: 5
  name: Createapricealert Response 201
  slug: createAPriceAlert-response-201
- key_count: 5
  name: Createapricealert Response 400
  slug: createAPriceAlert-response-400
- key_count: 5
  name: Createapricealert Response 401
  slug: createAPriceAlert-response-401
- key_count: 5
  name: Createapricealert Response 403
  slug: createAPriceAlert-response-403
- key_count: 5
  name: Createapricealert Response 404
  slug: createAPriceAlert-response-404
- key_count: 5
  name: Createapricealert Response 422
  slug: createAPriceAlert-response-422
- key_count: 5
  name: Createapricealert Response 429
  slug: createAPriceAlert-response-429
- key_count: 5
  name: Createapricealert Response 500
  slug: createAPriceAlert-response-500
- key_count: 4
  name: Createareply Request
  slug: createAReply-request
- key_count: 5
  name: Createagentportfolio Response 400
  slug: createAgentPortfolio-response-400
- key_count: 5
  name: Createagentportfolio Response 401
  slug: createAgentPortfolio-response-401
- key_count: 5
  name: Createagentportfolio Response 429
  slug: createAgentPortfolio-response-429
- key_count: 5
  name: Createagentportfolio Response 500
  slug: createAgentPortfolio-response-500
- key_count: 5
  name: Createagentportfoliousertoken Response 400
  slug: createAgentPortfolioUserToken-response-400
- key_count: 5
  name: Createagentportfoliousertoken Response 401
  slug: createAgentPortfolioUserToken-response-401
- key_count: 5
  name: Createagentportfoliousertoken Response 404
  slug: createAgentPortfolioUserToken-response-404
- key_count: 5
  name: Createagentportfoliousertoken Response 409
  slug: createAgentPortfolioUserToken-response-409
- key_count: 5
  name: Createagentportfoliousertoken Response 429
  slug: createAgentPortfolioUserToken-response-429
- key_count: 5
  name: Createagentportfoliousertoken Response 500
  slug: createAgentPortfolioUserToken-response-500
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 400
  slug: createAgentPortfolioUserTokenV2-response-400
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 401
  slug: createAgentPortfolioUserTokenV2-response-401
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 403
  slug: createAgentPortfolioUserTokenV2-response-403
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 404
  slug: createAgentPortfolioUserTokenV2-response-404
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 409
  slug: createAgentPortfolioUserTokenV2-response-409
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 429
  slug: createAgentPortfolioUserTokenV2-response-429
- key_count: 5
  name: Createagentportfoliousertokenv2 Response 500
  slug: createAgentPortfolioUserTokenV2-response-500
- key_count: 5
  name: Createagentportfoliov2 Response 400
  slug: createAgentPortfolioV2-response-400
- key_count: 5
  name: Createagentportfoliov2 Response 401
  slug: createAgentPortfolioV2-response-401
- key_count: 5
  name: Createagentportfoliov2 Response 429
  slug: createAgentPortfolioV2-response-429
- key_count: 5
  name: Createagentportfoliov2 Response 500
  slug: createAgentPortfolioV2-response-500
- key_count: 4
  name: Createcashaccount Request
  slug: createCashAccount-request
- key_count: 5
  name: Createcashaccount Response 202
  slug: createCashAccount-response-202
- key_count: 5
  name: Createcashaccount Response 409
  slug: createCashAccount-response-409
- key_count: 5
  name: Createcashaccount Response 422
  slug: createCashAccount-response-422
- key_count: 4
  name: Createdemoorder Request
  slug: createDemoOrder-request
- key_count: 5
  name: Createdemoorder Response 200
  slug: createDemoOrder-response-200
- key_count: 4
  name: Createrealorder Request
  slug: createRealOrder-request
- key_count: 5
  name: Createrealorder Response 200
  slug: createRealOrder-response-200
- key_count: 5
  name: Deleteapricealert Response 200
  slug: deleteAPriceAlert-response-200
- key_count: 5
  name: Deleteapricealert Response 401
  slug: deleteAPriceAlert-response-401
- key_count: 5
  name: Deleteapricealert Response 403
  slug: deleteAPriceAlert-response-403
- key_count: 5
  name: Deleteapricealert Response 404
  slug: deleteAPriceAlert-response-404
- key_count: 5
  name: Deleteapricealert Response 429
  slug: deleteAPriceAlert-response-429
- key_count: 5
  name: Deleteapricealert Response 500
  slug: deleteAPriceAlert-response-500
- key_count: 5
  name: Deleteagentportfolio Response 400
  slug: deleteAgentPortfolio-response-400
- key_count: 5
  name: Deleteagentportfolio Response 401
  slug: deleteAgentPortfolio-response-401
- key_count: 5
  name: Deleteagentportfolio Response 404
  slug: deleteAgentPortfolio-response-404
- key_count: 5
  name: Deleteagentportfolio Response 429
  slug: deleteAgentPortfolio-response-429
- key_count: 5
  name: Deleteagentportfolio Response 500
  slug: deleteAgentPortfolio-response-500
- key_count: 5
  name: Deleteagentportfoliousertoken Response 400
  slug: deleteAgentPortfolioUserToken-response-400
- key_count: 5
  name: Deleteagentportfoliousertoken Response 401
  slug: deleteAgentPortfolioUserToken-response-401
- key_count: 5
  name: Deleteagentportfoliousertoken Response 404
  slug: deleteAgentPortfolioUserToken-response-404
- key_count: 5
  name: Deleteagentportfoliousertoken Response 500
  slug: deleteAgentPortfolioUserToken-response-500
- key_count: 5
  name: Getagentportfolioallowedscopesv2 Response 401
  slug: getAgentPortfolioAllowedScopesV2-response-401
- key_count: 5
  name: Getagentportfolioallowedscopesv2 Response 429
  slug: getAgentPortfolioAllowedScopesV2-response-429
- key_count: 5
  name: Getagentportfolioallowedscopesv2 Response 500
  slug: getAgentPortfolioAllowedScopesV2-response-500
- key_count: 5
  name: Getagentportfolios Response 401
  slug: getAgentPortfolios-response-401
- key_count: 5
  name: Getagentportfolios Response 429
  slug: getAgentPortfolios-response-429
- key_count: 5
  name: Getagentportfolios Response 500
  slug: getAgentPortfolios-response-500
- key_count: 5
  name: Getaggregatedportfolio Response 200
  slug: getAggregatedPortfolio-response-200
- key_count: 5
  name: Getaggregatedportfoliodemo Response 200
  slug: getAggregatedPortfolioDemo-response-200
- key_count: 5
  name: Getassetshistory Response 200
  slug: getAssetsHistory-response-200
- key_count: 5
  name: Getauthenticateduserprofile Response 200
  slug: getAuthenticatedUserProfile-response-200
- key_count: 5
  name: Getbalancebyaccount Response 401
  slug: getBalanceByAccount-response-401
- key_count: 5
  name: Getbalancebyaccount Response 429
  slug: getBalanceByAccount-response-429
- key_count: 5
  name: Getbalancebyaccount Response 500
  slug: getBalanceByAccount-response-500
- key_count: 5
  name: Getbalances Response 401
  slug: getBalances-response-401
- key_count: 5
  name: Getbalances Response 429
  slug: getBalances-response-429
- key_count: 5
  name: Getbalances Response 500
  slug: getBalances-response-500
- key_count: 5
  name: Getbalancesbyaccounttype Response 401
  slug: getBalancesByAccountType-response-401
- key_count: 5
  name: Getbalancesbyaccounttype Response 429
  slug: getBalancesByAccountType-response-429
- key_count: 5
  name: Getbalancesbyaccounttype Response 500
  slug: getBalancesByAccountType-response-500
- key_count: 5
  name: Getcandles Response 200
  slug: getCandles-response-200
- key_count: 5
  name: Getcashaccountbyid Response 200
  slug: getCashAccountById-response-200
- key_count: 5
  name: Getcashaccountbyid Response 401
  slug: getCashAccountById-response-401
- key_count: 5
  name: Getcashaccountbyid Response 404
  slug: getCashAccountById-response-404
- key_count: 5
  name: Getcashaccountbyid Response 429
  slug: getCashAccountById-response-429
- key_count: 5
  name: Getcashaccountbyid Response 500
  slug: getCashAccountById-response-500
- key_count: 5
  name: Getcashaccountcreationstatus Response 200
  slug: getCashAccountCreationStatus-response-200
- key_count: 5
  name: Getcashaccounteligibility Response 200
  slug: getCashAccountEligibility-response-200
- key_count: 5
  name: Getcashaccounts Response 200
  slug: getCashAccounts-response-200
- key_count: 5
  name: Getcashaccounts Response 401
  slug: getCashAccounts-response-401
- key_count: 5
  name: Getcashaccounts Response 429
  slug: getCashAccounts-response-429
- key_count: 5
  name: Getcashaccounts Response 500
  slug: getCashAccounts-response-500
- key_count: 5
  name: Getclosingprices Response 200
  slug: getClosingPrices-response-200
- key_count: 5
  name: Getclubdashboarddata Response 401
  slug: getClubDashboardData-response-401
- key_count: 5
  name: Getclubdashboarddata Response 403
  slug: getClubDashboardData-response-403
- key_count: 5
  name: Getclubdashboarddata Response 429
  slug: getClubDashboardData-response-429
- key_count: 5
  name: Getclubdashboarddata Response 500
  slug: getClubDashboardData-response-500
- key_count: 4
  name: Getcost Request
  slug: getCost-request
- key_count: 5
  name: Getcost Response 200
  slug: getCost-response-200
- key_count: 4
  name: Getcostdemo Request
  slug: getCostDemo-request
- key_count: 5
  name: Getcostdemo Response 200
  slug: getCostDemo-response-200
- key_count: 5
  name: Getdemoaccountpnl Response 200
  slug: getDemoAccountPnl-response-200
- key_count: 5
  name: Getdemoorderforopeninfo Response 200
  slug: getDemoOrderForOpenInfo-response-200
- key_count: 5
  name: Getexposurehistory Response 200
  slug: getExposureHistory-response-200
- key_count: 5
  name: Gethistoricalbalancebyaccount Response 401
  slug: getHistoricalBalanceByAccount-response-401
- key_count: 5
  name: Gethistoricalbalancebyaccount Response 429
  slug: getHistoricalBalanceByAccount-response-429
- key_count: 5
  name: Gethistoricalbalancebyaccount Response 500
  slug: getHistoricalBalanceByAccount-response-500
- key_count: 5
  name: Gethistoricalbalances Response 401
  slug: getHistoricalBalances-response-401
- key_count: 5
  name: Gethistoricalbalances Response 429
  slug: getHistoricalBalances-response-429
- key_count: 5
  name: Gethistoricalbalances Response 500
  slug: getHistoricalBalances-response-500
- key_count: 5
  name: Gethistoricalbalancesbyaccounttype Response 401
  slug: getHistoricalBalancesByAccountType-response-401
- key_count: 5
  name: Gethistoricalbalancesbyaccounttype Response 429
  slug: getHistoricalBalancesByAccountType-response-429
- key_count: 5
  name: Gethistoricalbalancesbyaccounttype Response 500
  slug: getHistoricalBalancesByAccountType-response-500
- key_count: 4
  name: Getinstrumenteligibility Request
  slug: getInstrumentEligibility-request
- key_count: 5
  name: Getinstrumenteligibility Response 200
  slug: getInstrumentEligibility-response-200
- key_count: 4
  name: Getinstrumenteligibilitydemo Request
  slug: getInstrumentEligibilityDemo-request
- key_count: 5
  name: Getinstrumenteligibilitydemo Response 200
  slug: getInstrumentEligibilityDemo-response-200
- key_count: 4
  name: Getinstrumenteligibilitydemodeprecated Request
  slug: getInstrumentEligibilityDemoDeprecated-request
- key_count: 5
  name: Getinstrumenteligibilitydemodeprecated Response 200
  slug: getInstrumentEligibilityDemoDeprecated-response-200
- key_count: 4
  name: Getinstrumenteligibilitydeprecated Request
  slug: getInstrumentEligibilityDeprecated-request
- key_count: 5
  name: Getinstrumenteligibilitydeprecated Response 200
  slug: getInstrumentEligibilityDeprecated-response-200
- key_count: 5
  name: Getportfolio Response 200
  slug: getPortfolio-response-200
- key_count: 5
  name: Getportfoliocopiers Response 200
  slug: getPortfolioCopiers-response-200
- key_count: 5
  name: Getportfoliodemo Response 200
  slug: getPortfolioDemo-response-200
- key_count: 5
  name: Getpricealerts Response 200
  slug: getPriceAlerts-response-200
- key_count: 5
  name: Getpricealerts Response 401
  slug: getPriceAlerts-response-401
- key_count: 5
  name: Getpricealerts Response 403
  slug: getPriceAlerts-response-403
- key_count: 5
  name: Getpricealerts Response 429
  slug: getPriceAlerts-response-429
- key_count: 5
  name: Getpricealerts Response 500
  slug: getPriceAlerts-response-500
- key_count: 5
  name: Getrealaccountpnl Response 200
  slug: getRealAccountPnl-response-200
- key_count: 5
  name: Getrealorderforopeninfo Response 200
  slug: getRealOrderForOpenInfo-response-200
- key_count: 5
  name: Listcashaccounttransactions Response 200
  slug: listCashAccountTransactions-response-200
- key_count: 5
  name: Lookupdemoorder Response 200
  slug: lookupDemoOrder-response-200
- key_count: 5
  name: Lookuprealorder Response 200
  slug: lookupRealOrder-response-200
- key_count: 5
  name: Openlimitorder Response 200
  slug: openLimitOrder-response-200
- key_count: 5
  name: Openlimitorderdemo Response 200
  slug: openLimitOrderDemo-response-200
- key_count: 5
  name: Openmarketpositionbyamount Response 200
  slug: openMarketPositionByAmount-response-200
- key_count: 5
  name: Openmarketpositionbyamountdemo Response 200
  slug: openMarketPositionByAmountDemo-response-200
- key_count: 5
  name: Openmarketpositionbyunits Response 200
  slug: openMarketPositionByUnits-response-200
- key_count: 5
  name: Openmarketpositionbyunitsdemo Response 200
  slug: openMarketPositionByUnitsDemo-response-200
- key_count: 5
  name: Retrievecomprehensiveuserprofiledataaggregated Response 200
  slug: retrieveComprehensiveUserProfileDataAggregated-response-200
- key_count: 5
  name: Retrievegranularperformancedataspecifictime Response 200
  slug: retrieveGranularPerformanceDataSpecificTime-response-200
- key_count: 4
  name: Shareapost Request
  slug: shareAPost-request
- key_count: 4
  name: Updateapricealert Request
  slug: updateAPriceAlert-request
- key_count: 5
  name: Updateapricealert Response 200
  slug: updateAPriceAlert-response-200
- key_count: 5
  name: Updateapricealert Response 400
  slug: updateAPriceAlert-response-400
- key_count: 5
  name: Updateapricealert Response 401
  slug: updateAPriceAlert-response-401
- key_count: 5
  name: Updateapricealert Response 403
  slug: updateAPriceAlert-response-403
- key_count: 5
  name: Updateapricealert Response 404
  slug: updateAPriceAlert-response-404
- key_count: 5
  name: Updateapricealert Response 429
  slug: updateAPriceAlert-response-429
- key_count: 5
  name: Updateapricealert Response 500
  slug: updateAPriceAlert-response-500
- key_count: 5
  name: Updateagentportfoliousertoken Response 400
  slug: updateAgentPortfolioUserToken-response-400
- key_count: 5
  name: Updateagentportfoliousertoken Response 401
  slug: updateAgentPortfolioUserToken-response-401
- key_count: 5
  name: Updateagentportfoliousertoken Response 404
  slug: updateAgentPortfolioUserToken-response-404
- key_count: 5
  name: Updateagentportfoliousertoken Response 429
  slug: updateAgentPortfolioUserToken-response-429
- key_count: 5
  name: Updateagentportfoliousertoken Response 500
  slug: updateAgentPortfolioUserToken-response-500
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 400
  slug: updateAgentPortfolioUserTokenV2-response-400
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 401
  slug: updateAgentPortfolioUserTokenV2-response-401
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 403
  slug: updateAgentPortfolioUserTokenV2-response-403
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 404
  slug: updateAgentPortfolioUserTokenV2-response-404
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 429
  slug: updateAgentPortfolioUserTokenV2-response-429
- key_count: 5
  name: Updateagentportfoliousertokenv2 Response 500
  slug: updateAgentPortfolioUserTokenV2-response-500
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etoro.png
json_schemas:
- name: AccountBalanceData
  property_count: 9
  slug: AccountBalanceData
- name: AccountType
  property_count: 0
  slug: AccountType
- name: AgentPortfolioItem
  property_count: 7
  slug: AgentPortfolioItem
- name: AgentPortfolioUserTokenItem
  property_count: 9
  slug: AgentPortfolioUserTokenItem
- name: AggregatedPortfolioAccountTotals
  property_count: 6
  slug: AggregatedPortfolioAccountTotals
- name: AggregatedPortfolioInstrumentAggregate
  property_count: 22
  slug: AggregatedPortfolioInstrumentAggregate
- name: AggregatedPortfolioMirrorAggregate
  property_count: 9
  slug: AggregatedPortfolioMirrorAggregate
- name: AggregatedPortfolioMirrorTotals
  property_count: 7
  slug: AggregatedPortfolioMirrorTotals
- name: AggregatedPortfolioResponse
  property_count: 6
  slug: AggregatedPortfolioResponse
- name: AssetsHistoryAsset
  property_count: 4
  slug: AssetsHistoryAsset
- name: AssetsHistoryEntry
  property_count: 4
  slug: AssetsHistoryEntry
- name: AssetsHistoryResponse
  property_count: 2
  slug: AssetsHistoryResponse
- name: Attachment
  property_count: 6
  slug: Attachment
- name: Attachments
  property_count: 0
  slug: Attachments
- name: Avatar
  property_count: 4
  slug: Avatar
- name: BalancesErrorResponse
  property_count: 3
  slug: BalancesErrorResponse
- name: BankAccount
  property_count: 7
  slug: BankAccount
- name: BankAccountIdentifier
  property_count: 2
  slug: BankAccountIdentifier
- name: BankIdentifierEntry
  property_count: 2
  slug: BankIdentifierEntry
- name: BankTransferDetails
  property_count: 3
  slug: BankTransferDetails
- name: BusinessErrorResponse
  property_count: 2
  slug: BusinessErrorResponse
- name: Card
  property_count: 7
  slug: Card
- name: CardTransactionDetails
  property_count: 4
  slug: CardTransactionDetails
- name: CashAccount
  property_count: 5
  slug: CashAccount
- name: CashAccountContactInfo
  property_count: 6
  slug: CashAccountContactInfo
- name: CashAccountCreationStatusResponse
  property_count: 4
  slug: CashAccountCreationStatusResponse
- name: CashAccountEligibilityResponse
  property_count: 5
  slug: CashAccountEligibilityResponse
- name: CashAccountPrerequisite
  property_count: 1
  slug: CashAccountPrerequisite
- name: CashAccountTransaction
  property_count: 16
  slug: CashAccountTransaction
- name: CashAccountTransactionsResponse
  property_count: 2
  slug: CashAccountTransactionsResponse
- name: CashAccountUserInfo
  property_count: 3
  slug: CashAccountUserInfo
- name: CashAccountsResponse
  property_count: 2
  slug: CashAccountsResponse
- name: ClientPortfolio
  property_count: 13
  slug: ClientPortfolio
- name: ClubDashboardDataResponse
  property_count: 5
  slug: ClubDashboardDataResponse
- name: ClubInfo
  property_count: 4
  slug: ClubInfo
- name: ClubOffer
  property_count: 11
  slug: ClubOffer
- name: Comment
  property_count: 5
  slug: Comment
- name: CommentCreateRequest
  property_count: 2
  slug: CommentCreateRequest
- name: CommentUpdateRequest
  property_count: 2
  slug: CommentUpdateRequest
- name: CommentsResponse
  property_count: 2
  slug: CommentsResponse
- name: ContactInfo
  property_count: 5
  slug: ContactInfo
- name: ContactsResponse
  property_count: 1
  slug: ContactsResponse
- name: CopiersCurrentResponse
  property_count: 3
  slug: CopiersCurrentResponse
- name: CostBreakdown
  property_count: 3
  slug: CostBreakdown
- name: Counterparty
  property_count: 2
  slug: Counterparty
- name: CreateAgentPortfolioPartialResponse
  property_count: 6
  slug: CreateAgentPortfolioPartialResponse
- name: CreateAgentPortfolioRequest
  property_count: 8
  slug: CreateAgentPortfolioRequest
- name: CreateAgentPortfolioResponse
  property_count: 6
  slug: CreateAgentPortfolioResponse
- name: CreateAgentPortfolioUserTokenItem
  property_count: 8
  slug: CreateAgentPortfolioUserTokenItem
- name: CreateAgentPortfolioV2Request
  property_count: 7
  slug: CreateAgentPortfolioV2Request
- name: CreateAgentPortfolioV2Response
  property_count: 6
  slug: CreateAgentPortfolioV2Response
- name: CreateAgentPortfolioV2UserTokenItem
  property_count: 7
  slug: CreateAgentPortfolioV2UserTokenItem
- name: CreateCashAccountAcceptedResponse
  property_count: 3
  slug: CreateCashAccountAcceptedResponse
- name: CreateCashAccountRequest
  property_count: 2
  slug: CreateCashAccountRequest
- name: CreatePriceAlertRequest
  property_count: 2
  slug: CreatePriceAlertRequest
- name: CreateUserTokenRequest
  property_count: 5
  slug: CreateUserTokenRequest
- name: CreateUserTokenResponse
  property_count: 8
  slug: CreateUserTokenResponse
- name: CreateUserTokenV2Request
  property_count: 4
  slug: CreateUserTokenV2Request
- name: CuratedList
  property_count: 5
  slug: CuratedList
- name: CuratedListItem
  property_count: 1
  slug: CuratedListItem
- name: CuratedListsResponse
  property_count: 1
  slug: CuratedListsResponse
- name: DeletePriceAlertResponse
  property_count: 2
  slug: DeletePriceAlertResponse
- name: Discussion
  property_count: 7
  slug: Discussion
- name: DiscussionCreateRequest
  property_count: 2
  slug: DiscussionCreateRequest
- name: DiscussionUpdateRequest
  property_count: 2
  slug: DiscussionUpdateRequest
- name: DiscussionsPost
  property_count: 14
  slug: DiscussionsPost
- name: DiscussionsResponse
  property_count: 3
  slug: DiscussionsResponse
- name: DowngradeRiskResponse
  property_count: 2
  slug: DowngradeRiskResponse
- name: Emotion
  property_count: 6
  slug: Emotion
- name: EquityDetailsData
  property_count: 13
  slug: EquityDetailsData
- name: Error
  property_count: 4
  slug: Error
- name: ErrorResponse
  property_count: 2
  slug: ErrorResponse
- name: ExchangesResponse
  property_count: 1
  slug: ExchangesResponse
- name: ExposureHistoryEntry
  property_count: 3
  slug: ExposureHistoryEntry
- name: ExposureHistoryResponse
  property_count: 2
  slug: ExposureHistoryResponse
- name: ExposureItem
  property_count: 4
  slug: ExposureItem
- name: GainHistoryResponse
  property_count: 4
  slug: GainHistoryResponse
- name: GainPoint
  property_count: 2
  slug: GainPoint
- name: GeCopiersResponse
  property_count: 1
  slug: GeCopiersResponse
- name: GetAgentPortfoliosResponse
  property_count: 1
  slug: GetAgentPortfoliosResponse
- name: GetAllowedScopesResponse
  property_count: 1
  slug: GetAllowedScopesResponse
- name: GetBalancesResponse
  property_count: 4
  slug: GetBalancesResponse
- name: GetCostResponse
  property_count: 4
  slug: GetCostResponse
- name: GetHistoricalBalancesResponse
  property_count: 5
  slug: GetHistoricalBalancesResponse
- name: GetOrderInfoAsset
  property_count: 6
  slug: GetOrderInfoAsset
- name: GetOrderInfoOpeningData
  property_count: 12
  slug: GetOrderInfoOpeningData
- name: GetOrderInfoPositionExecution
  property_count: 13
  slug: GetOrderInfoPositionExecution
- name: GetOrderInfoResponse
  property_count: 26
  slug: GetOrderInfoResponse
- name: GetOrderInfoStatus
  property_count: 4
  slug: GetOrderInfoStatus
- name: HistoricalAccountData
  property_count: 13
  slug: HistoricalAccountData
- name: HistoricalDailySnapshotData
  property_count: 12
  slug: HistoricalDailySnapshotData
- name: InAppNotificationMessage
  property_count: 17
  slug: InAppNotificationMessage
- name: InAppNotificationsMetadata
  property_count: 1
  slug: InAppNotificationsMetadata
- name: InAppNotificationsResult
  property_count: 2
  slug: InAppNotificationsResult
- name: Instrument
  property_count: 64
  slug: Instrument
- name: InstrumentEligibility
  property_count: 20
  slug: InstrumentEligibility
- name: InstrumentEligibilityRequest
  property_count: 3
  slug: InstrumentEligibilityRequest
- name: InstrumentEligibilityResponse
  property_count: 4
  slug: InstrumentEligibilityResponse
- name: InstrumentSearchResponse
  property_count: 4
  slug: InstrumentSearchResponse
- name: InstrumentTypesResponse
  property_count: 1
  slug: InstrumentTypesResponse
- name: InstrumentsResponse
  property_count: 1
  slug: InstrumentsResponse
- name: InternalTransferDetails
  property_count: 1
  slug: InternalTransferDetails
- name: LeverageConfiguration
  property_count: 14
  slug: LeverageConfiguration
- name: LiveRatesResponse
  property_count: 1
  slug: LiveRatesResponse
- name: Market
  property_count: 11
  slug: Market
- name: MarketRecommendationsResponse
  property_count: 2
  slug: MarketRecommendationsResponse
- name: Mirror
  property_count: 26
  slug: Mirror
- name: OfferInBundle
  property_count: 2
  slug: OfferInBundle
- name: Order
  property_count: 16
  slug: Order
- name: OrderForClose
  property_count: 10
  slug: OrderForClose
- name: OrderForCloseMultiple
  property_count: 10
  slug: OrderForCloseMultiple
- name: OrderForOpen
  property_count: 23
  slug: OrderForOpen
- name: OrderForOpenInfoResponse
  property_count: 14
  slug: OrderForOpenInfoResponse
- name: OrderForOpenPositionInfo
  property_count: 8
  slug: OrderForOpenPositionInfo
- name: PaginationCursor
  property_count: 3
  slug: PaginationCursor
- name: PollCreateRequest
  property_count: 3
  slug: PollCreateRequest
- name: PortfolioResponse
  property_count: 1
  slug: PortfolioResponse
- name: PortfolioResponseWithPnl
  property_count: 1
  slug: PortfolioResponseWithPnl
- name: Position
  property_count: 36
  slug: Position
- name: Post
  property_count: 14
  slug: Post
- name: PriceAlert
  property_count: 7
  slug: PriceAlert
- name: PriceAlertCollectionResponse
  property_count: 1
  slug: PriceAlertCollectionResponse
- name: PriceAlertErrorResponse
  property_count: 2
  slug: PriceAlertErrorResponse
- name: PriceAlertMutationResponse
  property_count: 2
  slug: PriceAlertMutationResponse
- name: ProblemDetails
  property_count: 5
  slug: ProblemDetails
- name: PublicAggregatedInfoAccountStatus
  property_count: 0
  slug: PublicAggregatedInfoAccountStatus
- name: PublicAggregatedInfoPlayerStatus
  property_count: 0
  slug: PublicAggregatedInfoPlayerStatus
- name: PublicAggregatedInfoPlayerStatusReason
  property_count: 0
  slug: PublicAggregatedInfoPlayerStatusReason
- name: PublicAggregatedInfoResponse
  property_count: 1
  slug: PublicAggregatedInfoResponse
- name: PublicAggregatedInfoUiUserAvatar
  property_count: 4
  slug: PublicAggregatedInfoUiUserAvatar
- name: PublicAggregatedInfoUiUserBio
  property_count: 5
  slug: PublicAggregatedInfoUiUserBio
- name: PublicAggregatedInfoUser
  property_count: 30
  slug: PublicAggregatedInfoUser
- name: PublicErrorResponse
  property_count: 2
  slug: PublicErrorResponse
- name: RankingPeriod
  property_count: 0
  slug: RankingPeriod
- name: ScopeNameItem
  property_count: 1
  slug: ScopeNameItem
- name: SharePostRequest
  property_count: 4
  slug: SharePostRequest
- name: SharesResponse
  property_count: 2
  slug: SharesResponse
- name: StandardErrorResponse
  property_count: 4
  slug: StandardErrorResponse
- name: StaticEligibleOffer
  property_count: 7
  slug: StaticEligibleOffer
- name: StocksIndustriesResponse
  property_count: 1
  slug: StocksIndustriesResponse
- name: Svg
  property_count: 3
  slug: Svg
- name: TncInfo
  property_count: 2
  slug: TncInfo
- name: UnifiedOrderRequest
  property_count: 17
  slug: UnifiedOrderRequest
- name: UnifiedOrderRequestForRealCreateOrderDocs
  property_count: 16
  slug: UnifiedOrderRequestForRealCreateOrderDocs
- name: UnifiedOrderResponse
  property_count: 3
  slug: UnifiedOrderResponse
- name: UpdatePriceAlertRequest
  property_count: 1
  slug: UpdatePriceAlertRequest
- name: UpdateUserTokenRequest
  property_count: 4
  slug: UpdateUserTokenRequest
- name: UpdateUserTokenV2Request
  property_count: 3
  slug: UpdateUserTokenV2Request
- name: User
  property_count: 10
  slug: User
- name: UserOffersData
  property_count: 3
  slug: UserOffersData
- name: WatchlistItemDto
  property_count: 6
  slug: WatchlistItemDto
- name: WatchlistResponse
  property_count: 11
  slug: WatchlistResponse
- name: WatchlistsResponse
  property_count: 5
  slug: WatchlistsResponse
- name: Webinar
  property_count: 5
  slug: Webinar
- name: WebinarsResponse
  property_count: 2
  slug: WebinarsResponse
- name: candlesResponse
  property_count: 2
  slug: candlesResponse
- name: closingPricesResponse
  property_count: 0
  slug: closingPricesResponse
- name: AgentPortfolioApi_CreateUserTokenResponse
  property_count: 8
  slug: etoro-agent-portfolio-api-create-user-token-response
- name: AggregatedPortfolioDemoPostRequest
  property_count: 8
  slug: etoro-aggregated-portfolio-demo-post-request
- name: AggregatedPortfolioRealPostRequest
  property_count: 8
  slug: etoro-aggregated-portfolio-real-post-request
- name: AssetScore
  property_count: 3
  slug: etoro-asset-score
- name: AssetsHistoryResponse
  property_count: 2
  slug: etoro-assets-history-response
- name: BetaTestKeydataResponse
  property_count: 2
  slug: etoro-beta-test-keydata-response
- name: BffFacadeRequest
  property_count: 3
  slug: etoro-bff-facade-request
- name: candlesResponse
  property_count: 2
  slug: etoro-candles-response
- name: CashAccountTransactionsResponse
  property_count: 2
  slug: etoro-cash-account-transactions-response
- name: ClosedPositionEventsHistoryPage
  property_count: 2
  slug: etoro-closed-position-events-history-page
- name: closingPricesResponse
  property_count: 0
  slug: etoro-closing-prices-response
- name: ClubDashboardDataResponse
  property_count: 5
  slug: etoro-club-dashboard-data-response
- name: Comment
  property_count: 5
  slug: etoro-comment
- name: CopiersCurrentResponse
  property_count: 3
  slug: etoro-copiers-current-response
- name: CopyTradingCloseRequest
  property_count: 3
  slug: etoro-copy-trading-close-request
- name: CopyTradingEligibilityRequest
  property_count: 2
  slug: etoro-copy-trading-eligibility-request
- name: CopyTradingEligibilityResponse
  property_count: 5
  slug: etoro-copy-trading-eligibility-response
- name: CopyTradingRegisterRequest
  property_count: 3
  slug: etoro-copy-trading-register-request
- name: CopyTradingStatusResponse
  property_count: 7
  slug: etoro-copy-trading-status-response
- name: CreateAgentPortfolioPartialResponse
  property_count: 6
  slug: etoro-create-agent-portfolio-partial-response
- name: CreateAgentPortfolioV2Request
  property_count: 7
  slug: etoro-create-agent-portfolio-v2-request
- name: CreateAgentPortfolioV2Response
  property_count: 6
  slug: etoro-create-agent-portfolio-v2-response
- name: CreateApplicationBody
  property_count: 5
  slug: etoro-create-application-body
- name: CreateApplicationResponse
  property_count: 2
  slug: etoro-create-application-response
- name: CreatePriceAlertRequest
  property_count: 2
  slug: etoro-create-price-alert-request
- name: CreateSubAccountUserTokenRequest
  property_count: 4
  slug: etoro-create-sub-account-user-token-request
- name: CreateUserTokenV2Request
  property_count: 4
  slug: etoro-create-user-token-v2-request
- name: CustomerRankingResponse
  property_count: 1
  slug: etoro-customer-ranking-response
- name: DeletePriceAlertResponse
  property_count: 2
  slug: etoro-delete-price-alert-response
- name: EtoroTradingSubAccountsMoneyTransferRequest
  property_count: 2
  slug: etoro-etoro-trading-sub-accounts-money-transfer-request
- name: EtoroTradingSubAccountsOperationsApi_CreateUserTokenResponse
  property_count: 8
  slug: etoro-etoro-trading-sub-accounts-operations-api-create-user-token-response
- name: EtoroTradingSubAccountsOperationsApi_GetAllowedScopesResponse
  property_count: 1
  slug: etoro-etoro-trading-sub-accounts-operations-api-get-allowed-scopes-response
- name: ExposureHistoryResponse
  property_count: 2
  slug: etoro-exposure-history-response
- name: GainHistoryResponse
  property_count: 4
  slug: etoro-gain-history-response
- name: GeCopiersResponse
  property_count: 1
  slug: etoro-ge-copiers-response
- name: GetApplicationsResponse
  property_count: 1
  slug: etoro-get-applications-response
- name: GetBalancesResponse
  property_count: 4
  slug: etoro-get-balances-response
- name: GetHistoricalBalancesResponse
  property_count: 5
  slug: etoro-get-historical-balances-response
- name: GetOrderInfoResponse
  property_count: 26
  slug: etoro-get-order-info-response
- name: GetScopesResponse
  property_count: 1
  slug: etoro-get-scopes-response
- name: getUserDailyGainResponse
  property_count: 0
  slug: etoro-get-user-daily-gain-response
- name: getUserGainResponse
  property_count: 2
  slug: etoro-get-user-gain-response
- name: InAppNotificationsResult
  property_count: 2
  slug: etoro-in-app-notifications-result
- name: InstrumentSearchResponse
  property_count: 4
  slug: etoro-instrument-search-response
- name: InstrumentsResponse
  property_count: 1
  slug: etoro-instruments-response
- name: ListUserTokensResponse
  property_count: 1
  slug: etoro-list-user-tokens-response
- name: LiveRatesResponse
  property_count: 1
  slug: etoro-live-rates-response
- name: MarketRecommendationsResponse
  property_count: 2
  slug: etoro-market-recommendations-response
- name: meResponse
  property_count: 13
  slug: etoro-me-response
- name: MoneyTransferRequest
  property_count: 6
  slug: etoro-money-transfer-request
- name: MoneyTransferResponse
  property_count: 2
  slug: etoro-money-transfer-response
- name: OrderForCloseInfoResponse
  property_count: 18
  slug: etoro-order-for-close-info-response
- name: OrderForOpenInfoResponse
  property_count: 14
  slug: etoro-order-for-open-info-response
- name: PortfolioResponse
  property_count: 1
  slug: etoro-portfolio-response
- name: PortfolioSearchResponse
  property_count: 1
  slug: etoro-portfolio-search-response
- name: Post
  property_count: 14
  slug: etoro-post
- name: PriceAlertCollectionResponse
  property_count: 1
  slug: etoro-price-alert-collection-response
- name: PriceAlertMutationResponse
  property_count: 2
  slug: etoro-price-alert-mutation-response
- name: PriceCandleCoverage
  property_count: 3
  slug: etoro-price-candle-coverage
- name: PriceCandlesPage
  property_count: 7
  slug: etoro-price-candles-page
- name: PublicAggregatedInfoResponse
  property_count: 1
  slug: etoro-public-aggregated-info-response
- name: RankingSummaryResponse
  property_count: 2
  slug: etoro-ranking-summary-response
- name: RankingTagsResponse
  property_count: 1
  slug: etoro-ranking-tags-response
- name: RankingsListResponse
  property_count: 2
  slug: etoro-rankings-list-response
- name: RankingsMultipleResponse
  property_count: 1
  slug: etoro-rankings-multiple-response
- name: RotateClientSecretResponse
  property_count: 2
  slug: etoro-rotate-client-secret-response
- name: searchInstrumentsResponse
  property_count: 1
  slug: etoro-search-instruments-response
- name: StockbackPromoStatus
  property_count: 10
  slug: etoro-stockback-promo-status
- name: TokenedResponse
  property_count: 1
  slug: etoro-tokened-response
- name: TradingDemoAdminApi_UnifiedOrderRequest
  property_count: 18
  slug: etoro-trading-demo-admin-api-unified-order-request
- name: TradingRealAdminApi_UnifiedOrderRequest
  property_count: 18
  slug: etoro-trading-real-admin-api-unified-order-request
- name: TransferFeeConfigurationRow
  property_count: 5
  slug: etoro-transfer-fee-configuration-row
- name: TransferLimitRow
  property_count: 4
  slug: etoro-transfer-limit-row
- name: TransferLookupResult
  property_count: 1
  slug: etoro-transfer-lookup-result
- name: TransferableBalanceResponse
  property_count: 6
  slug: etoro-transferable-balance-response
- name: UpdateApplicationBody
  property_count: 5
  slug: etoro-update-application-body
- name: UpdateApplicationResponse
  property_count: 1
  slug: etoro-update-application-response
- name: UpdatePriceAlertRequest
  property_count: 1
  slug: etoro-update-price-alert-request
- name: UpdateSubAccountUserTokenRequest
  property_count: 3
  slug: etoro-update-sub-account-user-token-request
- name: UpdateUserTokenV2Request
  property_count: 3
  slug: etoro-update-user-token-v2-request
- name: WatchlistComponentResponse
  property_count: 7
  slug: etoro-watchlist-component-response
- name: WatchlistItemDto
  property_count: 6
  slug: etoro-watchlist-item-dto
- name: WatchlistResponse
  property_count: 11
  slug: etoro-watchlist-response
- name: WatchlistsResponse
  property_count: 5
  slug: etoro-watchlists-response
- name: gainEntry
  property_count: 2
  slug: gainEntry
- name: getUserDailyGainResponse
  property_count: 0
  slug: getUserDailyGainResponse
- name: getUserGainResponse
  property_count: 2
  slug: getUserGainResponse
- name: meResponse
  property_count: 13
  slug: meResponse
jsonld:
- class_count: 120
  name: Etoro Context
  property_count: 389
  slug: etoro-context
layout: provider
mcp_servers:
- description: ''
  name: eToro MCP Server
  slug: mcp
- description: ''
  name: eToro MCP Server
  slug: mcp-2
modified: '2026-06-13'
name: eToro
nav: Providers
network: true
overview: 'eToro publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Agent Portfolios API, Balances API, Cash Accounts API, and 31 more. Tagged areas include Social Trading, Copy Trading, Investing, Market Data, and Portfolio Management.


  The eToro catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  eToro''s developer surface includes authentication, support, API reference, developer portal, documentation, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 33
rate_limits:
- limit_count: 2
  name: eToro Rate Limits
  slug: etoro-rate-limits
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: eToro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: etoro-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: eToro API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 19
  slug: etoro-rules
scopes:
- name: eToro Scopes
  scope_count: 33
  slug: etoro-scopes
  summary_line: 33 scopes · authorizationCode
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.6
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 33.3
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 92.6
      derived: 0
      marker_coverage: 92.6
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/etoro/etoro-2026-06-20T180841.png
security:
- kind: authentication
  name: eToro Authentication
  slug: etoro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: eToro Domain Security
  slug: etoro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: etoro-create-and-list-subaccounts
  slug: etoro-create-and-list-subaccounts
  url: https://artifacts.apis.io/etoro/skills/etoro-create-and-list-subaccounts.md
- name: etoro-manage-sub-account-user-token
  slug: etoro-manage-sub-account-user-token
  url: https://artifacts.apis.io/etoro/skills/etoro-manage-sub-account-user-token.md
- name: etoro-open-market-position-and-close
  slug: etoro-open-market-position-and-close
  url: https://artifacts.apis.io/etoro/skills/etoro-open-market-position-and-close.md
- name: etoro-open-market-position-demo
  slug: etoro-open-market-position-demo
  url: https://artifacts.apis.io/etoro/skills/etoro-open-market-position-demo.md
slug: etoro
tags:
- Social Trading
- Copy Trading
- Investing
- Market Data
- Portfolio Management
- Fintech
- Trading
- Stocks
- Cryptocurrency
- ETFs
website: https://www.etoro.com/
---

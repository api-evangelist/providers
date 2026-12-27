---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 3
  name: Archera Agentic Access
  operation_count: 28
  slug: archera-agentic-access
  summary_line: 28 operations · 9 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Partner API for onboarding customers, managing their optimization strategies, and creating marketplace offers through AWS CPPO, Microsoft MPO / ISV-to-CSP Private Offer, and Google MCPO programs.
  name: Archera Partner API
  slug: archera-partner-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: API for managing commitment plans
  name: Archera Commitment Plans API
  phrasing_intents:
  - id: getV1OrgByOrgIdCommitmentPlansByPlanId
    intent: Get a commitment plan
    question: What does a specific commitment plan cover and how much will it save?
  - id: postV1OrgByOrgIdCommitmentPlansByPlanIdApply
    intent: Buy a commitment plan
    question: How do I actually purchase a commitment plan?
  - id: getV1OrgByOrgIdCommitmentPlansDefault
    intent: List default commitment plans
    question: What are the three default commitment plans for my cloud provider?
  - id: getV1OrgByOrgIdCommitmentPlansRecommended
    intent: Get the recommended commitment plan
    question: Which commitment plan does Archera recommend for my usage?
  - id: getV1OrgByOrgIdCommitmentPlansByPlanIdLineItems
    intent: List a commitment plan's line items
    question: Which commitment purchases are in a given plan?
  - id: getV1OrgByOrgIdCommitmentPlansByPlanIdResourceMatches
    intent: Map resources to commitment purchases
    question: How do my resources map to commitment purchases in a plan?
  - id: getV1OrgByOrgIdCommitmentPlansByPlanIdComparison
    intent: Compare a plan at different terms
    question: What would my plan look like at a 3-year term?
  phrasing_ops: 7
  slug: archera-commitment-plans-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: API for retrieving and analyzing cloud commitment inventory, including Reserved Instances, Savings Plans, and Azure Reserved VM Instances. Provides access to detailed commitment data, utilization metr
  name: Archera Commitments API
  phrasing_intents:
  - id: getV1OrgByOrgIdCommitments
    intent: List cloud commitments for a period
    question: How much of my cloud spend is locked in commitments for a given period?
  - id: getV1OrgByOrgIdCommitmentsIds
    intent: Get commitment IDs for a period
    question: Can I get just the IDs of commitments for a time period?
  - id: getV1OrgByOrgIdCommitmentsChart
    intent: Chart commitment spend and utilization over time
    question: How has my commitment utilization trended day by day?
  phrasing_ops: 3
  slug: archera-commitments-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: API for commitment exchange recommendations
  name: Archera Exchanges API
  phrasing_intents:
  - id: getV1OrgByOrgIdExchangesRecommendations
    intent: Get Azure reservation exchange recommendations
    question: Which Azure Reserved Instances can I exchange for a better price?
  - id: postV1OrgByOrgIdExchangesRecommendationsApply
    intent: Apply an Azure reservation exchange
    question: How do I exchange one Azure Reserved Instance for another?
  phrasing_ops: 2
  slug: archera-exchanges-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: High level metrics to track commitment performance.
  name: Archera Metrics API
  phrasing_intents:
  - id: getV1OrgByOrgIdMetrics
    intent: Get cloud commitment metrics for a provider
    question: How much have I saved on cloud commitments with a given provider?
  phrasing_ops: 1
  slug: archera-metrics-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: Endpoints for organizations accessible to the authenticated user
  name: Archera Orgs API
  phrasing_intents:
  - id: getV1Orgs
    intent: List organizations I can access
    question: Which organizations can I see as a user?
  phrasing_ops: 1
  slug: archera-orgs-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: API for retrieving and analyzing infrastructure resources
  name: Archera Resources API
  phrasing_intents:
  - id: getV1OrgByOrgIdResources
    intent: List an organization's infrastructure resources
    question: Which compute instances and databases does my organization have, and what are they costing?
  - id: getV1OrgByOrgIdResourcesByResourceIdDailyUsage
    intent: Get daily usage of a resource
    question: How much has a specific resource used each day over a date range?
  phrasing_ops: 2
  slug: archera-resources-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: API for uploading billing files for savings analysis
  name: Archera Uploads API
  phrasing_intents:
  - id: postV1OrgByOrgIdUploads
    intent: Upload a billing file for savings analysis
    question: How do I upload a PDF or CSV billing file for savings analysis?
  - id: getV1OrgByOrgIdUploadsByUploadId
    intent: Check a billing file upload status
    question: Has my uploaded billing file finished processing?
  phrasing_ops: 2
  slug: archera-uploads-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: OAuth 2.0 discovery endpoints (JWKS and Authorization Server Metadata)
  name: Archera Well-Known API
  phrasing_intents:
  - id: getWellKnownJwksJson
    intent: Get the JWKS for JWT verification
    question: Where do I get the public keys to verify Archera JWTs?
  - id: getWellKnownOauthAuthorizationServer
    intent: Get OAuth 2.0 authorization server metadata
    question: What OAuth endpoints and scopes does the authorization server support?
  phrasing_ops: 2
  slug: archera-well-known-api
- baseURL: https://api.archera.ai
  baseurl_source: declared
  description: OAuth 2.0 authorization endpoints for third-party integrations
  name: Archera O Auth API
  phrasing_intents:
  - id: getOauthAuthorize
    intent: Start the OAuth consent flow
    question: How do I send a user to the React consent page for OAuth?
  - id: postOauthAuthorize
    intent: Record the user's consent decision
    question: How does the React consent page send the user's approval back to the client?
  - id: postOauthToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an OAuth authorization code into access and refresh tokens?
  - id: getOauthSessions
    intent: List my active OAuth sessions
    question: Which OAuth clients have I authorized and still have active sessions?
  - id: deleteOauthSessionsByTokenId
    intent: Revoke one OAuth session
    question: How do I revoke a single OAuth session by its token ID?
  - id: postOauthRevokeAll
    intent: Revoke all OAuth sessions at once
    question: How do I sign out of every OAuth client in one call?
  - id: postOauthRevoke
    intent: Revoke an access or refresh token
    question: How do I invalidate a leaked access token?
  - id: postOauthRegister
    intent: Register an OAuth client
    question: How do I register a new OAuth client with Archera?
  phrasing_ops: 8
  slug: archera-oauth-api
artifact_total: 31
collections:
- collection_type: open
  name: Archera.ai Commitment Plans API
  slug: open-archera-commitment-plans-api
- collection_type: open
  name: Archera.ai Commitment Plans Commitments API
  slug: open-archera-commitments-api
- collection_type: open
  name: Archera.ai Commitment Plans Exchanges API
  slug: open-archera-exchanges-api
- collection_type: open
  name: Archera.ai Commitment Plans Metrics API
  slug: open-archera-metrics-api
- collection_type: open
  name: Archera.ai Commitment Plans OAuth API
  slug: open-archera-oauth-api
- collection_type: open
  name: Archera.ai Commitment Plans Orgs API
  slug: open-archera-orgs-api
- collection_type: open
  name: Archera.ai Commitment Plans Resources API
  slug: open-archera-resources-api
- collection_type: open
  name: Archera.ai Commitment Plans Uploads API
  slug: open-archera-uploads-api
- collection_type: open
  name: Archera.ai Commitment Plans Well-Known API
  slug: open-archera-well-known-api
common:
- group: commercial
  href: https://artifacts.apis.io/archera/plans/archera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archera-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.archera.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/archera/capabilities/archera-capability-edges.yml
  title: Archera Business Capability Map
  type: CapabilityMap
  url: capabilities/archera-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/archera/overlays/archera-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/archera-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://archera.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.archera.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.archera.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.archera.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.archera.ai/getting-started/how-to-sign-up-with-archera
- group: auth
  href: https://artifacts.apis.io/archera/authentication/archera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/archera/scopes/archera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archera-scopes.yml
- group: agent
  href: https://artifacts.apis.io/archera/mcp/archera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/archera/well-known/archera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archera-well-known.yml
- group: design
  href: https://artifacts.apis.io/archera/conventions/archera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archera-conventions.yml
- group: design
  href: https://artifacts.apis.io/archera/errors/archera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/archera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/archera/lifecycle/archera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/archera/conformance/archera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archera-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.archera.ai/trust
- group: auth
  href: https://artifacts.apis.io/archera/security/archera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/archera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/archera/security/archera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archera-domain-security.yml
- group: design
  href: https://artifacts.apis.io/archera/data-model/archera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/archera-data-model.yml
- group: agent
  href: https://artifacts.apis.io/archera/agentic-access/archera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/archera-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/archera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/archera/llms/archera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archera-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.archera.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://help.archera.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.archera.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.archera.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.archera.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archera.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archera.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/archera/terms/archera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archera/privacy/archera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archera/compliance/archera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/archera-compliance.yml
- group: other
  href: https://artifacts.apis.io/archera/eligibility/archera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/archera/data-license/archera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archera-data-license.yml
created: '2026-07-17'
description: Archera is a cloud financial operations (FinOps) platform that helps organizations reduce cloud spend by 20-30% through intelligent commitment management and insured, short-term cloud commitments across AWS, Azure, and Google Cloud. Its Guaranteed Commitments (Guaranteed Savings Plans, Guaranteed Reserved Instances, and Guaranteed Committed Use Discounts) provide flexible terms as short as 30 days with risk protection for unused capacity. The Archera Public API exposes commitment plans, commitments, exchanges, metrics, resources, orgs, and uploads over a REST v1 interface authenticated with an API key or OAuth 2.0 (Authorization Code + PKCE), and Archera operates a hosted remote MCP server so AI assistants can query cloud cost data and optimization recommendations directly. A Partner API supports onboarding customers and creating marketplace offers via AWS CPPO, Microsoft MPO, and Google MCPO.
finops:
- has_sources: true
  method: derived
  name: Archera Finops
  primary_unit: platform
  service_category: ''
  slug: archera-finops
  template: false
image: https://cdn.prod.website-files.com/66df18fcc90988b3a2c38285/677d4bc397e85ea0e180addb_1654705931-website-link-preview.avif
layout: provider
mcp_servers:
- description: Archera operates and hosts a remote MCP (Model Context Protocol) server that connects an AI assistant to a user's Archera account — cloud commitments, cost data, and optimization recommendations. Stre
  name: Archera MCP Server
  slug: archera
modified: '2026-10-06'
name: Archera
nav: Providers
network: true
overview: 'Archera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Commitment Plans API, Commitments API, Exchanges API, and 7 more. Tagged areas include Company, Developer Tools, FinOps, Cloud Cost Management, and Cloud Commitments.


  The Archera catalog on APIs.io includes 1 Spectral governance ruleset.


  Archera''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 29 more developer resources.'
plans:
- name: Archera Plans Pricing
  plan_count: 2
  slug: archera-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Archera API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 7
  slug: archera-rules
scopes:
- name: Archera Scopes
  scope_count: 4
  slug: archera-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.46
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 50.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/archera/archera-2026-07-25T201044.png
security:
- kind: authentication
  name: Archera Authentication
  slug: archera-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Archera Domain Security
  slug: archera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Archera Trust Center
  slug: archera-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Review and apply a recommended commitment plan
  slug: archera-apply-recommended-plan
  url: https://artifacts.apis.io/archera/skills/archera-apply-recommended-plan.md
- name: Optimize commitments via exchange recommendations
  slug: archera-optimize-exchanges
  url: https://artifacts.apis.io/archera/skills/archera-optimize-exchanges.md
- name: Review cloud commitment coverage and savings
  slug: archera-review-commitment-coverage
  url: https://artifacts.apis.io/archera/skills/archera-review-commitment-coverage.md
slug: archera
tags:
- Company
- Developer Tools
- FinOps
- Cloud Cost Management
- Cloud Commitments
- Cost Optimization
- MCP
- Amazon Web Services
- Microsoft Azure
- Google Cloud
- Reserved Instances
website: https://archera.ai
---

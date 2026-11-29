---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 108
  human_in_the_loop: 11
  name: Ory Agentic Access
  operation_count: 206
  slug: ory-agentic-access
  summary_line: 206 operations · 108 acting · 11 human-in-the-loop
api_count: 17
apis:
- baseURL_template: https://{project-slug}.projects.oryapis.com
  baseurl_source: spec_template
  description: APIs for managing email and SMS message delivery.
  name: Ory Courier API
  slug: ory-courier-api
- description: Endpoints used by frontend applications (e.g. Single-Page-App, Native Apps, Server Apps, ...) to manage a user's own profile.
  name: Ory Frontend API
  slug: ory-frontend-api
- description: APIs for managing identities.
  name: Ory Identity API
  slug: ory-identity-api
- description: JSON Web Keys
  name: Ory Jwk API
  slug: ory-jwk-api
- description: Service Metadata
  name: Ory Metadata API
  slug: ory-metadata-api
- description: OpenID Connect
  name: Ory Oidc API
  slug: ory-oidc-api
- description: The permission API from Ory — 4 operation(s) for permission.
  name: Ory Permission API
  slug: ory-permission-api
- description: The relationship API from Ory — 4 operation(s) for relationship.
  name: Ory Relationship API
  slug: ory-relationship-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network workspace / project subscriptions.
  name: Ory Billing API
  slug: ory-billing-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network event stream configuration.
  name: Ory Event Streams API
  slug: ory-event-streams-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Privileged Kratos identity and session management.
  name: Ory Identity (Admin) API
  slug: ory-identity-admin-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Public Kratos flows for login, registration, recovery, verification, settings, logout, and sessions.
  name: Ory Identity (Self-Service) API
  slug: ory-identity-self-service-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Privileged Hydra client, token, consent, and key management.
  name: Ory OAuth2 (Admin) API
  slug: ory-oauth2-admin-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Public OAuth2 / OpenID Connect provider endpoints (Hydra).
  name: Ory OAuth2 (Public) API
  slug: ory-oauth2-public-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: B2B organization management for SSO.
  name: Ory Organizations API
  slug: ory-organizations-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Keto permission checks, expand, and namespace reads.
  name: Ory Permissions API
  slug: ory-permissions-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network project API token management.
  name: Ory Project Tokens API
  slug: ory-project-tokens-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Ory Network Console project management.
  name: Ory Projects API
  slug: ory-projects-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Keto relationship-tuple writes and OPL syntax checks.
  name: Ory Relationships API
  slug: ory-relationships-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: OAuth 2.0
  name: Ory O Auth2 API
  slug: ory-oauth2-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: Well-Known Endpoints
  name: Ory .well Known API
  slug: ory-well-known-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The Decisions API from Ory — 1 operation(s) for decisions.
  name: Ory Decisions API
  slug: ory-decisions-api
- baseURL: https://{project-slug}.projects.oryapis.com
  baseurl_source: declared
  description: The Rules API from Ory — 2 operation(s) for rules.
  name: Ory Rules API
  slug: ory-rules-api
artifact_total: 63
collections:
- collection_type: open
  name: Ory Hydra api API
  slug: open-ory-api-api
- collection_type: open
  name: Ory Hydra api courier API
  slug: open-ory-courier-api
- collection_type: open
  name: Ory Hydra api frontend API
  slug: open-ory-frontend-api
- collection_type: open
  name: Ory Hydra API
  slug: open-ory-hydra
- collection_type: open
  name: Ory Hydra api identity API
  slug: open-ory-identity-api
- collection_type: open
  name: Ory Hydra api jwk API
  slug: open-ory-jwk-api
- collection_type: open
  name: Ory Keto API
  slug: open-ory-keto
- collection_type: open
  name: Ory Identities API
  slug: open-ory-kratos
- collection_type: open
  name: Ory Hydra api metadata API
  slug: open-ory-metadata-api
- collection_type: open
  name: Ory Network Billing API
  slug: open-ory-network-billing-api
- collection_type: open
  name: Ory Network Billing Courier API
  slug: open-ory-network-courier-api
- collection_type: open
  name: Ory Network Billing Event Streams API
  slug: open-ory-network-event-streams-api
- collection_type: open
  name: Ory Network Billing Identity (Admin) API
  slug: open-ory-network-identity-admin-api
- collection_type: open
  name: Ory Network Billing Identity (Self-Service) API
  slug: open-ory-network-identity-self-service-api
- collection_type: open
  name: Ory Network Billing OAuth2 (Admin) API
  slug: open-ory-network-oauth2-admin-api
- collection_type: open
  name: Ory Network Billing OAuth2 (Public) API
  slug: open-ory-network-oauth2-public-api
- collection_type: open
  name: Ory Network Billing Organizations API
  slug: open-ory-network-organizations-api
- collection_type: open
  name: Ory Network Billing Permissions API
  slug: open-ory-network-permissions-api
- collection_type: open
  name: Ory Network Billing Project Tokens API
  slug: open-ory-network-project-tokens-api
- collection_type: open
  name: Ory Network Billing Projects API
  slug: open-ory-network-projects-api
- collection_type: open
  name: Ory Network Billing Relationships API
  slug: open-ory-network-relationships-api
- collection_type: open
  name: Ory Network API
  slug: open-ory-network
- collection_type: open
  name: Ory Oathkeeper API
  slug: open-ory-oathkeeper
- collection_type: open
  name: Ory Hydra api oAuth2 API
  slug: open-ory-oauth2-api
- collection_type: open
  name: Ory Hydra api oidc API
  slug: open-ory-oidc-api
- collection_type: open
  name: Ory Hydra api permission API
  slug: open-ory-permission-api
- collection_type: open
  name: Ory Hydra api relationship API
  slug: open-ory-relationship-api
- collection_type: open
  name: Ory Hydra api wellknown API
  slug: open-ory-wellknown-api
common:
- group: commercial
  href: https://artifacts.apis.io/ory/plans/ory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ory/rate-limits/ory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ory/finops/ory-finops.yml
  title: ''
  type: FinOps
  url: finops/ory-finops.yml
- group: other
  href: https://artifacts.apis.io/ory/capabilities/ory-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ory-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ory/hydra/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ory/hydra/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ory/hydra/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ory/hydra/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ory/hydra/blob/master/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/ory/hydra/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/ory/agentic-access/ory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ory-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ory/security/ory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ory/authentication/ory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ory/scopes/ory-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ory-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ory-corp
- group: company
  title: ''
  type: Website
  url: https://www.ory.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ory.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ory
- group: company
  title: ''
  type: Blog
  url: https://www.ory.com/blog/
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/ory/mcp
- group: other
  href: https://artifacts.apis.io/ory/compliance/ory-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ory-compliance.yml
created: '2026-03-25'
description: Ory is an open source identity infrastructure platform providing OAuth2 and OpenID Connect (Hydra), identity and user management (Kratos), permissions and authorization (Keto), and a reverse proxy with policy enforcement (Oathkeeper).
finops:
- has_sources: true
  method: derived
  name: Ory Finops
  primary_unit: subscription
  service_category: ''
  slug: ory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ory.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Ory
nav: Providers
network: true
overview: 'Ory publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Courier API, Frontend API, Identity API, and 20 more. Tagged areas include Authentication, Authorization, Identity, OAuth, and OpenID Connect.


  The Ory catalog on APIs.io includes 1 Spectral governance ruleset.


  Ory''s developer surface includes authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Ory Plans Pricing
  plan_count: 5
  slug: ory-plans-pricing
- name: Ory Price Estimates
  plan_count: 0
  slug: ory-price-estimates
random_paper: 8
rate_limits:
- limit_count: 8
  name: Ory Rate Limits
  slug: ory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Ory API Rules
  rule_count: 64
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 15
  slug: ory-rules
scopes:
- name: Ory Scopes
  scope_count: 3
  slug: ory-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: base
      contribution: 5.97
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 40.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.5
    catalog_earned_first_party: 12.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 32.1
    discoverability: 68.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 52.2
      derived: 0
      marker_coverage: 0.0
      total: 23
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/ory/ory-2026-06-20T191212.png
security:
- kind: authentication
  name: Ory Authentication
  slug: ory-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Ory Domain Security
  slug: ory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ory Vulnerability Disclosure
  slug: ory-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Ory Trust Center
  slug: ory-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: ory
tags:
- Authentication
- Authorization
- Identity
- OAuth
- OpenID Connect
- Open Source
- Identity Federation
website: https://www.ory.com
---

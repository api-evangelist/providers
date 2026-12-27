---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated REST API for the Bishop Fox Cosmos attack-surface management platform. Exposes the customer's discovered asset inventory through /v5/asset-view/* resources (domains, subdomains, dns-reco
  name: Bishop Fox Cosmos API (v5)
  slug: bishop-fox-cosmos-api-v5
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://bishopfox.com/feeds/blog.rss
- group: company
  title: ''
  type: Website
  url: https://bishopfox.com/
- group: start
  title: ''
  type: Portal
  url: https://cosmos.bishopfox.com/
- group: start
  title: ''
  type: Login
  url: https://cosmos.bishopfox.com/
- group: company
  title: ''
  type: Blog
  url: https://bishopfox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://bishopfox.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BishopFox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bishopfox.com/privacy-statement
- group: auth
  title: ''
  type: Security
  url: https://bishopfox.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/bishop-fox/security/bishop-fox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bishop-fox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bishop-fox/well-known/bishop-fox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bishop-fox-security.txt
- group: agent
  href: https://artifacts.apis.io/bishop-fox/well-known/bishop-fox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bishop-fox-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bishop-fox/security/bishop-fox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bishop-fox-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bishop-fox/llms/bishop-fox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bishop-fox-llms.txt
- group: auth
  href: https://artifacts.apis.io/bishop-fox/authentication/bishop-fox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bishop-fox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bishop-fox/scopes/bishop-fox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bishop-fox-scopes.yml
- group: design
  href: https://artifacts.apis.io/bishop-fox/conventions/bishop-fox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bishop-fox-conventions.yml
- group: design
  href: https://artifacts.apis.io/bishop-fox/errors/bishop-fox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bishop-fox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bishop-fox/data-model/bishop-fox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bishop-fox-data-model.yml
- group: design
  href: https://artifacts.apis.io/bishop-fox/lifecycle/bishop-fox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bishop-fox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bishop-fox/conformance/bishop-fox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bishop-fox-conformance.yml
- group: build
  href: https://artifacts.apis.io/bishop-fox/packages/bishop-fox-packages.yml
  title: ''
  type: Packages
  url: packages/bishop-fox-packages.yml
- group: build
  title: ''
  type: OpenSourceTools
  url: https://bishopfox.com/tools
- group: other
  href: https://artifacts.apis.io/bishop-fox/privacy/bishop-fox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bishop-fox-privacy-policy.yml
created: '2026-08-02'
description: Bishop Fox is an offensive security firm delivering penetration testing, red teaming, application and cloud security assessment, and continuous threat exposure management. Its managed Cosmos platform keeps a living inventory of an organization's external attack surface — domains, subdomains, DNS records, network ranges, IP addresses, open ports, and IP/hostname services — pairing continuous automated discovery with human operator validation so customers receive triaged, exploitable findings instead of scanner noise. Customers consume Cosmos data programmatically through the authenticated Cosmos v5 REST API at api.cosmos.bishopfox.com, secured with OAuth 2.0 client-credentials tokens issued by Bishop Fox's Auth0 tenant against the cosmos_public audience, and through bi-directional Jira and ServiceNow integrations plus AWS, GCP, Azure, Cloudflare, and Oracle cloud connectors. Bishop Fox also publishes a widely used open-source offensive-security toolkit — Sliver, CloudFox, sj
  (Swagger Jacker), jsluice, and aimap — from its GitHub organization.
image: https://assets.bishopfox.com/prod-1437/Images/og/_1200x630_crop_center-center_82_none/services-v1.jpg
layout: provider
modified: '2026-10-06'
name: Bishop Fox
nav: Providers
network: true
overview: 'Bishop Fox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Offensive Security, Penetration Testing, and Attack Surface Management.


  Bishop Fox''s developer surface includes developer portal, engineering blog, support, authentication, and 20 more developer resources.'
random_paper: 23
scopes:
- name: Bishop Fox Scopes
  scope_count: 7
  slug: bishop-fox-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 15.1
      score: 38.7
      weight: 0.15
    base: 19.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bishop-fox/bishop-fox-2026-08-07T162514.png
security:
- kind: authentication
  name: Bishop Fox Authentication
  slug: bishop-fox-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Bishop Fox Domain Security
  slug: bishop-fox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bishop Fox Vulnerability Disclosure
  slug: bishop-fox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bishop-fox
tags:
- Company
- Cybersecurity
- Offensive Security
- Penetration Testing
- Attack Surface Management
- Exposure Management
- Red Teaming
- Vulnerability Management
- Security Findings
- Asset Discovery
- Continuous Threat Exposure Management
- OAuth
- Authentication
website: https://bishopfox.com/
---

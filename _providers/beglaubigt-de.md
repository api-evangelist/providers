---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Beglaubigt API provides RESTful endpoints for notarization and incorporation services.
  name: Beglaubigt API
  slug: beglaubigt-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/beglaubigt-de/authentication/beglaubigt-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beglaubigt-de-authentication.yml
- group: agent
  href: https://artifacts.apis.io/beglaubigt-de/llms/beglaubigt-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beglaubigt-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/beglaubigt-de/mcp/beglaubigt-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beglaubigt-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/beglaubigt-de/hosts/beglaubigt-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beglaubigt-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/beglaubigt-de/vendors/beglaubigt-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beglaubigt-de-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.beglaubigt.de/login
- group: auth
  href: https://artifacts.apis.io/beglaubigt-de/security/beglaubigt-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beglaubigt-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beglaubigt.de/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beglaubigt.de/
- group: company
  title: ''
  type: Blog
  url: https://beglaubigt.de/blog
- group: operate
  title: ''
  type: Support
  url: https://beglaubigt.de/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beglaubigt.de/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beglaubigt.de/datenschutz
- group: commercial
  href: https://artifacts.apis.io/beglaubigt-de/terms/beglaubigt-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beglaubigt-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beglaubigt-de/privacy/beglaubigt-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beglaubigt-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beglaubigt-de/eligibility/beglaubigt-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beglaubigt-de-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: API endpoints require an Authorization Bearer token, and no public OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.beglaubigt.de/incorporation/post
  reason: auth-required
  state: gated
created: '2026-11-02'
description: Beglaubigt is the first digital notary for Europe, offering digital certifications and GmbH/UG company formations under eIDAS. With apostille valid in over 120 countries, prices start at €99. Over 25,000 customers trust our services.
image: https://images.prismic.io/beglaubigt/aaAPVsFoBIGEg2ej_meta-new.jpg?auto=format,compress
layout: provider
mcp_servers:
- description: Remote MCP server at api.beglaubigt.de.
  name: Beglaubigt MCP Server
  slug: beglaubigt-de-mcp-yml
modified: '2026-11-02'
name: Beglaubigt
nav: Providers
network: true
overview: 'Beglaubigt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Notary, Legal Tech, eIDAS, Document Verification, and Startups.


  Beglaubigt''s developer surface includes authentication, documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Beglaubigt Authentication
  slug: beglaubigt-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Beglaubigt Domain Security
  slug: beglaubigt-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beglaubigt-de
tags:
- Digital Notary
- Legal Tech
- eIDAS
- Document Verification
- Startups
website: https://beglaubigt.de/
---

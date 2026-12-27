---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Titleman provides an AI operating system for real estate developers; the developer portal lists documentation but no machine-readable API spec was found.
  name: Titleman API
  slug: titleman-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/titleman-ai/conformance/titleman-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/titleman-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/titleman-ai/llms/titleman-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/titleman-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/titleman-ai/well-known/titleman-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/titleman-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/titleman-ai/well-known/titleman-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/titleman-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/titleman-ai/hosts/titleman-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/titleman-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/titleman-ai/vendors/titleman-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/titleman-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://titleman.ai/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://titleman.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://titleman.ai/news
- group: start
  title: ''
  type: Login
  url: https://titleman.ai/signin
- group: other
  title: ''
  type: Leadership
  url: https://titleman.ai/property-management/team
- group: auth
  href: https://artifacts.apis.io/titleman-ai/security/titleman-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/titleman-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/titleman-ai/security/titleman-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titleman-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://titleman.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://titleman.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://titleman.ai/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://titleman.ai/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://titleman.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://titleman.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://titleman.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://titleman.ai/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://os.titleman.ai/mcp
  - status: 200
    url: https://titleman.ai/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Titleman provides an autonomous operating system for commercial real estate, enabling automated deal discovery, acquisitions, asset and property management, legal, finance, and HR functions. The platform leverages AI to streamline workflows, improve efficiency, and empower real estate professionals with data-driven insights across the property lifecycle.
image: https://titleman.ai/assets/images/og-share-1200x630.png
layout: provider
modified: '2026-11-26'
name: Titleman
nav: Providers
network: true
overview: 'Titleman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Automation, Property Management, and Fintech.


  Titleman''s developer surface includes documentation, engineering blog, pricing, support, and 17 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 78.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Titleman Domain Security
  slug: titleman-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Titleman Vulnerability Disclosure
  slug: titleman-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: titleman-ai
tags:
- Real Estate
- Artificial Intelligence
- Automation
- Property Management
- Fintech
website: https://titleman.ai/
---

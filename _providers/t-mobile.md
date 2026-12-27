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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: T-Mobile operates a developer portal that provides programmatic access to T-Mobile services for partners, enterprises, and IoT customers. Specific API documentation requires partner registration.
  name: T-Mobile Developer Portal
  slug: developer-portal
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/t-mobile/security/t-mobile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/t-mobile-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/t-mobile/security/t-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-mobile-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tmobile
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/t-mobile
- group: company
  title: ''
  type: Website
  url: https://www.t-mobile.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.t-mobile.com/
- group: other
  title: ''
  type: Business
  url: https://www.t-mobile.com/business
- group: other
  title: ''
  type: IoT
  url: https://www.t-mobile.com/business/iot
- group: company
  title: ''
  type: About
  url: https://www.t-mobile.com/our-story
- group: company
  title: ''
  type: News
  url: https://www.t-mobile.com/news
- group: company
  title: ''
  type: Investors
  url: https://investor.t-mobile.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.t-mobile.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.t-mobile.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tmobile/magentaA11y
created: '2026-05-05'
description: A major American wireless network operator and the second-largest carrier in the United States. Known for its Un-carrier strategy disrupting the wireless industry with simplified plans, no-contract offerings, and aggressive 5G network expansion.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/t-mobile.png
layout: provider
modified: '2026-05-16'
name: T-Mobile
nav: Providers
network: true
overview: 'T-Mobile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Wireless, Mobile, and 5G.


  T-Mobile''s developer surface includes product news and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.4
      score: 6.8
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/t-mobile/t-mobile-2026-10-11T193727.png
security:
- kind: domain-security
  name: T-Mobile Domain Security
  slug: t-mobile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: T-Mobile Trust Center
  slug: t-mobile-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: t-mobile
tags:
- Telecommunications
- Wireless
- Mobile
- 5G
website: https://www.t-mobile.com/
---

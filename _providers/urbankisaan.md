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
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/urbankisaan/security/urbankisaan-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/urbankisaan-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/urbankisaan/llms/urbankisaan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbankisaan-llms.txt
- group: auth
  href: https://artifacts.apis.io/urbankisaan/well-known/urbankisaan-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/urbankisaan-www-security.txt
- group: auth
  href: https://artifacts.apis.io/urbankisaan/well-known/urbankisaan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/urbankisaan-security.txt
- group: agent
  href: https://artifacts.apis.io/urbankisaan/well-known/urbankisaan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urbankisaan-well-known.yml
- group: other
  href: https://artifacts.apis.io/urbankisaan/hosts/urbankisaan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/urbankisaan-hosts.yml
- group: other
  href: https://artifacts.apis.io/urbankisaan/vendors/urbankisaan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/urbankisaan-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://urbankisaan.com/
- group: auth
  href: https://artifacts.apis.io/urbankisaan/security/urbankisaan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/urbankisaan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/urbankisaan/security/urbankisaan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbankisaan-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://urbankisaan.com/about
- group: operate
  title: ''
  type: Support
  url: https://urbankisaan.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://urbankisaan.com/press
- group: other
  title: ''
  type: Research
  url: https://urbankisaan.com/research
- group: commercial
  title: ''
  type: Legal
  url: https://urbankisaan.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbankisaan.com/PrivacyPolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbankisaan.com/terms-conditions-of-sale
created: '2026-12-24'
description: UrbanKisaan is an AI company for plant biology, founded in 2020 and headquartered in Hyderabad, India, and backed by Y Combinator (W20). It builds models that read plant DNA and predict traits and yield (aadi, jeeva), speed-breeding rooms (GeneRush) and turnkey indoor farms (GrowRush), farm and genetic-data chat assistants (PhenoFlow, GenoFlow), and sells seed genetics and liquid crop nutrition to growers. Its public website documents no developer API.
image: https://urbankisaan.com/og/urbankisaan.png
layout: provider
modified: '2026-12-24'
name: UrbanKisaan
nav: Providers
network: true
overview: 'UrbanKisaan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Artificial Intelligence, and Plant Genomics.


  UrbanKisaan''s developer surface includes support, legal docs, and 15 more developer resources.'
plans:
- name: UrbanKisaan Plans Pricing
  plan_count: 0
  slug: urbankisaan-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: UrbanKisaan Rate Limits
  slug: urbankisaan-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UrbanKisaan Domain Security
  slug: urbankisaan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UrbanKisaan Vulnerability Disclosure
  slug: urbankisaan-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: urbankisaan
tags:
- Company
- Agriculture
- AgTech
- Artificial Intelligence
- Plant Genomics
- Indoor Farming
- Seed Breeding
- India
website: https://urbankisaan.com/
---

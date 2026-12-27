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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cintra Supply Agentic Access
  operation_count: 1
  slug: cintrasupply-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Submit a bill of materials to receive a priced quote via email.
  name: Quote Desk
  slug: quote-desk
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/cintrasupply-com/agentic-access/cintrasupply-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cintrasupply-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cintrasupply-com/rules/cintrasupply-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cintrasupply-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cintrasupply-com/errors/cintrasupply-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cintrasupply-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cintrasupply-com/conformance/cintrasupply-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cintrasupply-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cintrasupply-com/llms/cintrasupply-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cintrasupply-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cintrasupply-com/hosts/cintrasupply-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cintrasupply-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cintrasupply-com/vendors/cintrasupply-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cintrasupply-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cintrasupply.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cintrasupply.com/privacy
- group: auth
  href: https://artifacts.apis.io/cintrasupply-com/security/cintrasupply-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cintrasupply-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cintrasupply.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cintrasupply.com/journal
- group: operate
  title: ''
  type: Contact
  url: https://www.cintrasupply.com/contact
- group: other
  title: ''
  type: Government
  url: https://www.cintrasupply.com/government
- group: commercial
  href: https://artifacts.apis.io/cintrasupply-com/terms/cintrasupply-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cintrasupply-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cintrasupply-com/privacy/cintrasupply-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cintrasupply-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cintrasupply-com/eligibility/cintrasupply-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cintrasupply-com-eligibility.yml
created: '2026-11-03'
description: Cintra Supply is a US wholesale distributor of industrial and operational supplies, offering multi‑category B2B products such as MRO, janitorial, packaging, safety, electrical, datacom, IT hardware, batteries, backup power, and HVAC. They provide quotes in minutes with nationwide delivery and no minimum order requirements, serving customers across the United States.
image: https://www.cintrasupply.com/static/og-card.png
layout: provider
modified: '2026-11-03'
name: Cintra Supply
nav: Providers
network: true
overview: 'Cintra Supply is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wholesale, Industrial Supplies, B2B, and Quote Service.


  The Cintra Supply catalog on APIs.io includes 1 Spectral governance ruleset.


  Cintra Supply''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Cintra Supply API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: cintrasupply-com-rules
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cintrasupply-com/cintrasupply-com-2026-12-08T200048.png
security:
- kind: domain-security
  name: Cintra Supply Domain Security
  slug: cintrasupply-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cintrasupply-com
tags:
- Company
- Wholesale
- Industrial Supplies
- B2B
- Quote Service
website: https://www.cintrasupply.com/
---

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
- group: design
  href: https://artifacts.apis.io/just-appraised/conformance/just-appraised-conformance.yml
  title: ''
  type: Conformance
  url: conformance/just-appraised-conformance.yml
- group: other
  href: https://artifacts.apis.io/just-appraised/hosts/just-appraised-hosts.yml
  title: ''
  type: Hosts
  url: hosts/just-appraised-hosts.yml
- group: other
  href: https://artifacts.apis.io/just-appraised/vendors/just-appraised-vendors.yml
  title: ''
  type: Vendors
  url: vendors/just-appraised-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.alltus.com/built-for/management/
- group: auth
  href: https://artifacts.apis.io/just-appraised/security/just-appraised-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/just-appraised-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/just-appraised/security/just-appraised-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/just-appraised-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.justappraised.com
- group: company
  title: ''
  type: About
  url: https://www.alltus.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.alltus.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.alltus.com/book-a-demo/
- group: auth
  title: ''
  type: Security
  url: https://www.alltus.com/security/privacy-and-security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alltus.com/security/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alltus.com/security/terms-of-service/
created: '2026-12-17'
description: 'Just Appraised Inc., which now operates under the name Alltus (alltus.com: "Just Appraised is now Alltus. Same company, same team, same ownership, same products"), builds AI software for local government. Founded in 2017 to serve property Assessors with Deeds Automation, it now offers products for deeds and auto-indexing, exemption audit, appeals, forms, front desk and 311 resident service, used by assessors, clerks, tax collectors, appeals boards and utility billing teams. Y Combinator backed. No public developer API or documentation is published on its site.'
image: https://www.alltus.com/apple-icon.png
layout: provider
modified: '2026-12-17'
name: Just Appraised
nav: Providers
network: true
overview: Just Appraised is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Local Government, Property Assessment, and Artificial Intelligence.
plans:
- name: Just Appraised Plans Pricing
  plan_count: 0
  slug: just-appraised-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Just Appraised Rate Limits
  slug: just-appraised-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Just Appraised Domain Security
  slug: just-appraised-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Just Appraised Vulnerability Disclosure
  slug: just-appraised-vulnerability-disclosure
  summary_line: no policy recorded
slug: just-appraised
tags:
- Company
- GovTech
- Local Government
- Property Assessment
- Artificial Intelligence
- Document Automation
- Property Tax
website: https://www.justappraised.com
---

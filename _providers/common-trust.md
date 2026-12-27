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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/common-trust/well-known/common-trust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/common-trust-well-known.yml
- group: other
  href: https://artifacts.apis.io/common-trust/hosts/common-trust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/common-trust-hosts.yml
- group: other
  href: https://artifacts.apis.io/common-trust/vendors/common-trust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/common-trust-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.common-trust.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.common-trust.com/blog
- group: auth
  href: https://artifacts.apis.io/common-trust/security/common-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/common-trust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.common-trust.com/
- group: other
  href: https://artifacts.apis.io/common-trust/privacy/common-trust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/common-trust-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.common-trust.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Common Trust provides guidance and resources for employee ownership trusts (EOTs), helping companies transition to employee ownership models. The platform offers educational content, playbooks, case studies, webinars, and tools such as an EOT fit analyzer. It serves business owners, advisors, and stakeholders interested in exploring EOT structures as alternatives to traditional ownership, aiming to promote inclusive and sustainable business ownership.
layout: provider
modified: '2026-10-09'
name: Common Trust
nav: Providers
network: true
overview: 'Common Trust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Ownership, Trust, EOT, and Advisory.


  Common Trust''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/common-trust/common-trust-2026-11-03T124940.png
security:
- kind: domain-security
  name: Common Trust Domain Security
  slug: common-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: common-trust
tags:
- Company
- Employee Ownership
- Trust
- EOT
- Advisory
website: https://www.common-trust.com/
---

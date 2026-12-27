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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/ted-com/conformance/ted-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ted-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ted-com/llms/ted-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ted-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ted-com/well-known/ted-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ted-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ted-com/hosts/ted-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ted-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ted-com/vendors/ted-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ted-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ted.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ted.com/about/our-organization/our-policies-terms/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ted.com/participate/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.ted.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ted.com/
- group: auth
  href: https://artifacts.apis.io/ted-com/security/ted-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ted-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ted.com/
- group: other
  href: https://artifacts.apis.io/ted-com/privacy/ted-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ted-com-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: TED's developer documentation is served via JavaScript-rendered help pages with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.ted.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: TED is a global nonprofit devoted to ideas worth spreading, offering a platform for talks, performances, and educational content across a wide range of topics including science, technology, design, and global issues. Its mission is to spark curiosity and inspire change through powerful storytelling and accessible media, reaching millions worldwide via its website, mobile apps, and partner initiatives.
image: https://pi.tedcdn.com/r/pl.tedcdn.com/social/ted-logo-fb.png?v=wAff13s?
layout: provider
modified: '2026-10-28'
name: TED
nav: Providers
network: true
overview: 'TED is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Non-Profit, Education, and Technology.


  TED''s developer surface includes support, getting-started guide, engineering blog, documentation, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ted-com/ted-com-2026-11-03T144403.png
security:
- kind: domain-security
  name: TED Domain Security
  slug: ted-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ted-com
tags:
- Company
- Media
- Non-Profit
- Education
- Technology
- Entertainment
website: https://ted.com/
---

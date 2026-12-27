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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cytotronics/security/cytotronics-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cytotronics-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cytotronics/well-known/cytotronics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cytotronics-well-known.yml
- group: other
  href: https://artifacts.apis.io/cytotronics/hosts/cytotronics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytotronics-hosts.yml
- group: other
  href: https://artifacts.apis.io/cytotronics/vendors/cytotronics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cytotronics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cytotronics.com/about/news/
- group: other
  title: ''
  type: Leadership
  url: https://cytotronics.com/about/team/
- group: auth
  href: https://artifacts.apis.io/cytotronics/security/cytotronics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cytotronics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cytotronics/security/cytotronics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytotronics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cytotronics.com
- group: docs
  title: ''
  type: Documentation
  url: https://cytotronics.com/pixel-systems/technology/
- group: company
  title: ''
  type: Blog
  url: https://cytotronics.com/resources/?_selection_2=blog
- group: operate
  title: ''
  type: Support
  url: https://cytotronics.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cytotronics.com/privacy-policy/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://cytotronics.com/vulnerability-disclosure-policy/
- group: other
  href: https://artifacts.apis.io/cytotronics/privacy/cytotronics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cytotronics-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: The technology documentation page loads content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://cytotronics.com/pixel-systems/technology/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: CytoTronics develops advanced pixel-based cell biology platforms that enable high‑throughput, high‑density electrophysiology and imaging for drug discovery and phenotypic screening. Their Pixel system integrates semiconductor micro‑electrode arrays with cloud‑based analytics to provide real‑time, single‑cell resolution data across diverse biological applications, supporting researchers in vascular, stem‑cell, cardiovascular, neurological and oncology studies.
image: https://cytotronics.com/wp-content/uploads/2024/09/cytronics-logo.png
layout: provider
modified: '2026-10-21'
name: CytoTronics
nav: Providers
network: true
overview: 'CytoTronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Biology, Electrophysiology, Drug Discovery, and Phenotypic Screening.


  CytoTronics'' developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 13.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cytotronics/cytotronics-2026-11-03T130006.png
security:
- kind: domain-security
  name: CytoTronics Domain Security
  slug: cytotronics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CytoTronics Vulnerability Disclosure
  slug: cytotronics-vulnerability-disclosure
  summary_line: no policy recorded
slug: cytotronics
tags:
- Biotechnology
- Cell Biology
- Electrophysiology
- Drug Discovery
- Phenotypic Screening
website: https://cytotronics.com
---

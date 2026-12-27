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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/atomic-machines/hosts/atomic-machines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomic-machines-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomic-machines/vendors/atomic-machines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomic-machines-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicmachines
- group: auth
  href: https://artifacts.apis.io/atomic-machines/security/atomic-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomicmachines.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atomicmachines.com/privacypolicy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.atomicmachines.com/join
- group: start
  title: ''
  type: SignUp
  url: https://www.atomicmachines.com/join
- group: other
  href: https://artifacts.apis.io/atomic-machines/privacy/atomic-machines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomic-machines-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: The site serves only a JavaScript shell with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.atomicmachines.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Atomic Machines is a manufacturing technology company developing automation systems that enable flexible, precision assembly for small‑batch and custom products. Its platform combines robotics, vision systems, and software to streamline production workflows, improve scalability, and reduce time‑to‑market. Founded in 2019 by Jeff Holden and Prashant Patil, Atomic Machines is headquartered in Berkeley, California, and focuses on industrial robotics and advanced manufacturing solutions.
image: https://images.squarespace-cdn.com/content/v1/5e3eafb762402c0ce35af896/1593725289569-5OTARBMYQVFVNRKI02S3/FFCD_Brass_0012AutoContrast.jpg
layout: provider
modified: '2026-09-26'
name: Atomic Machines
nav: Providers
network: true
overview: 'Atomic Machines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Robotics, Automation, and Silicon.


  Atomic Machines'' developer surface includes getting-started guide, signup flow, and 7 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomic-machines/atomic-machines-2026-10-11T100735.png
security:
- kind: domain-security
  name: Atomic Machines Domain Security
  slug: atomic-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atomic-machines
tags:
- Company
- Manufacturing
- Robotics
- Automation
- Silicon
- MEMS
website: https://www.atomicmachines.com/
---

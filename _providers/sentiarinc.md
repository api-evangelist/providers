---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/sentiarinc/hosts/sentiarinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sentiarinc-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentiar
- group: auth
  href: https://artifacts.apis.io/sentiarinc/security/sentiarinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentiarinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentiar.com
- group: company
  title: ''
  type: Blog
  url: https://sentiar.com/blog
- group: other
  title: ''
  type: RSSFeed
  url: https://sentiar.com/rss.xml
coverage:
  checked: '2026-12-24'
  detail: SentiAR's single-page Astro site (sentiar.com) markets FDA-cleared AR hardware for EP labs and links only to a blog, RSS feed and contact emails; no API, docs or developer host is published, contract probes on sentiar.com and api.sentiar.com found nothing, and the github.com/sentiar org has no public repos.
  evidence:
  - status: 200
    url: https://sentiar.com
  - status: 200
    url: https://sentiar.com/blog
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SentiAR, Inc. is a St. Louis, Missouri medical technology company building a real-time, multi-modal holographic augmented reality platform for cardiac electrophysiology (EP) labs. Its FDA-cleared products are VistaMD, a hands-free virtual screen system that anchors EGM, ICE, fluoroscopy and ablation feeds in the physician's field of view, and CommandEP, a holographic visualization system that turns real-time catheter data into a 3D hologram of the patient's anatomy, supported by the PARADIGM clinical study. No public developer API or documentation is published on its website.
image: https://sentiar.com/favicon.ico
layout: provider
modified: '2026-12-24'
name: SentiAR
nav: Providers
network: true
overview: 'SentiAR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Augmented Reality, Cardiac Electrophysiology, and Healthcare.


  SentiAR''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: SentiAR Plans Pricing
  plan_count: 0
  slug: sentiarinc-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: SentiAR Rate Limits
  slug: sentiarinc-rate-limits
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SentiAR Domain Security
  slug: sentiarinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentiarinc
tags:
- Company
- Medical Devices
- Augmented Reality
- Cardiac Electrophysiology
- Healthcare
- Holographic Visualization
- Mixed Reality
website: https://sentiar.com
---

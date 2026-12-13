---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://qumranet.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.redhat.com/en/technologies/cloud-computing/openshift/virtualization — a different registrable domain (qumranet.com -> redhat.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://qumranet.com
- group: other
  title: ''
  type: Acquirer
  url: https://www.redhat.com/en/technologies/virtualization/enterprise-virtualization
created: '2026-07-17'
description: 'Qumranet was an Israeli software company that developed the Kernel-based Virtual Machine (KVM) hypervisor and the SPICE remote-desktop protocol, along with the SolidICE virtual desktop infrastructure product. It was acquired by Red Hat in September 2008, after which its technologies were folded into Red Hat''s virtualization portfolio (Red Hat Enterprise Virtualization / RHEV) and contributed upstream to the Linux kernel and open-source communities. Qumranet no longer exists as an independent company: the qumranet.com domain now issues a permanent (301) redirect to Red Hat''s enterprise virtualization page, and there is no independent Qumranet developer program, API surface, or documentation to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qumranet.png
layout: provider
modified: '2026-07-20'
name: Qumranet
nav: Providers
network: true
overview: Qumranet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtualization, KVM, SPICE, and Hypervisor.
random_paper: 9
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qumranet/qumranet-2026-09-02T152709.png
slug: qumranet
tags:
- Company
- Virtualization
- KVM
- SPICE
- Hypervisor
- Virtual Desktop Infrastructure
- Acquired
- Red Hat
- Open Source
website: https://qumranet.com
---

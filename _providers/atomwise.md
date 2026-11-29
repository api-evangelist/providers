---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.atomwise.com'', ''status'': 301, ''note'': ''declared website redirects to https://numerionlabs.ai/ — a different registrable domain (atomwise.com -> numerionlabs.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/atomwise/security/atomwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomwise.com
- group: other
  title: ''
  type: Successor
  url: https://numerionlabs.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomwise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atomwise-inc-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AtomwiseInc
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/atomwise
created: '2026-05-23'
description: Atomwise pioneered the use of deep convolutional neural networks for structure-based drug discovery, with its AtomNet platform applying AI to virtual screening of small molecules against protein targets. The company ran the Artificial Intelligence Molecular Screen (AIMS) academic collaboration program, partnered with biotech and pharma companies on discovery contracts, and built an internal pipeline of small-molecule programs. As of 2026, atomwise.com redirects to Numerion Labs (numerionlabs.ai), reflecting an apparent rebrand or successor entity that positions itself as an AI superplatform exploring drug-like chemical space with programs in immune and inflammatory diseases. Atomwise never exposed a public commercial API; AtomNet screening was delivered to partners as a service. The legacy GitHub organization (github.com/atomwise) hosts no public repositories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atomwise.png
layout: provider
modified: '2026-05-23'
name: Atomwise
nav: Providers
network: true
overview: Atomwise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, Biotechnology, Pharmaceuticals, Structure-Based Drug Design, and Virtual Screening.
random_paper: 15
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomwise/atomwise-2026-06-20T172535.png
security:
- kind: domain-security
  name: Atomwise Domain Security
  slug: atomwise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atomwise
tags:
- Drug Discovery
- Biotechnology
- Pharmaceuticals
- Structure-Based Drug Design
- Virtual Screening
- Deep Learning
- Convolutional Neural Networks
- Atom Net
- Small Molecule
- Cheminformatics
- AIMS Program
- Numerion Labs
website: https://www.atomwise.com
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://aetion.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.datavant.com/ — a different registrable domain (aetion.com -> datavant.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Datavant
  type: ParentCompany
  url: https://apis.io/providers/datavant/
- group: auth
  href: https://artifacts.apis.io/aetion/security/aetion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aetion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aetion.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aetion
- group: operate
  title: ''
  type: Support
  url: https://support.aetion.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datavant.com/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aetion_stock/
coverage:
  checked: '2026-08-06'
  detail: Aetion was absorbed into Datavant when the acquisition closed on 11 July 2025, and every path on aetion.com — including /.well-known/* — now answers HTTP 301 into www.datavant.com, so there is no Aetion-origin developer surface left to read; the only Aetion host still serving anything of its own is the customer support portal at support.aetion.com, a Salesforce Experience Cloud community.
  evidence:
  - status: 301
    url: https://aetion.com/
  - status: 301
    url: https://aetion.com/technology/platform/
  - status: 301
    url: https://aetion.com/.well-known/agent-card.json
  - status: 503
    url: https://support.aetion.com/
  - status: 200
    url: https://github.com/aetion
  reason: defunct
  state: none
created: '2026-08-06'
description: 'Aetion is a healthcare technology company that builds real-world evidence (RWE) software for biopharma, medical device manufacturers, payers and regulators. Its Aetion Evidence Platform (AEP) turns claims, electronic health record, registry, patient-reported and trial data into transparent, reproducible, regulatory-grade evidence, delivered as a set of applications: Discover for exploratory analysis, Substantiate for study implementation, Activate as a low-code plus hosted-code workbench, and Generate for synthetic data. Founded by two Harvard Medical School professors, Aetion was acquired by Datavant; the acquisition closed 11 July 2025 and Aetion now operates inside Datavant''s Life Sciences business. As of this profile the aetion.com domain redirects wholesale to datavant.com and Aetion publishes no standalone developer program, public API reference or machine-readable specification.'
image: https://avatars.githubusercontent.com/u/54075156?v=4
layout: provider
modified: '2026-08-06'
name: Aetion
nav: Providers
network: true
overview: 'Aetion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real-World Evidence, Healthcare, Life Sciences, and Clinical Research.


  Aetion''s developer surface includes support and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aetion/aetion-2026-08-07T161016.png
security:
- kind: domain-security
  name: Aetion Domain Security
  slug: aetion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aetion
tags:
- Company
- Real-World Evidence
- Healthcare
- Life Sciences
- Clinical Research
- Health Data
- Data Analytics
website: https://aetion.com/
---

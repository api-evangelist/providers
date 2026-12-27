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
- group: auth
  href: https://artifacts.apis.io/scorpion-therapeutics/security/scorpion-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorpion-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scorpiontx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scorpiontx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scorpiontherapeutics
- group: company
  title: ''
  type: Press
  url: https://investor.lilly.com/news-releases/news-release-details/lilly-acquire-scorpion-therapeutics-mutant-selective-pi3ka
coverage:
  checked: '2026-08-05'
  detail: Scorpion's own site no longer serves the company — https://www.scorpiontx.com/ 302-redirects every request to Eli Lilly's January 2025 acquisition press release, and the only first-party technical surface left is a four-repo GitHub org of computational-chemistry forks and an STX-721 molecular-dynamics data-availability README, with no API, SDK or spec anywhere.
  evidence:
  - status: 302
    url: https://www.scorpiontx.com/
  - status: 404
    url: https://www.scorpiontx.com/openapi.json
  - status: 404
    url: https://www.scorpiontx.com/llms.txt
  - status: 403
    url: https://www.scorpiontx.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/scorpiontx
  reason: defunct
  state: none
created: '2026-08-05'
description: 'Scorpion Therapeutics is a clinical-stage precision oncology biotechnology company founded in 2020 and headquartered in Boston, Massachusetts. It pursued what it called Precision Oncology 2.0 — integrating target discovery, medicinal chemistry and translational medicine to produce mutant-selective small-molecule cancer drugs — led by STX-478, an oral mutant-selective PI3K-alpha inhibitor in Phase 1/2 trials for breast cancer and other advanced solid tumors, and STX-721, a covalent EGFR/HER2 exon 20 inhibitor. In January 2025 Eli Lilly agreed to acquire Scorpion and its PI3K-alpha program in a transaction valued at up to $2.5 billion, with the non-PI3K-alpha pipeline and staff spun into a separate independent company. Scorpion is a drug developer, not a software vendor: it publishes no API, SDK, developer portal or machine-readable specification, and its own domain now redirects to the acquirer''s announcement.'
image: https://avatars.githubusercontent.com/u/73207155?v=4
layout: provider
modified: '2026-08-05'
name: Scorpion Therapeutics
nav: Providers
network: true
overview: Scorpion Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Precision Medicine.
random_paper: 19
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.08
  coverage:
    artifact_dirs: 4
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
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scorpion Therapeutics Domain Security
  slug: scorpion-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scorpion-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Precision Medicine
- Drug Discovery
- Life Sciences
- Clinical Research
website: https://www.scorpiontx.com/
---

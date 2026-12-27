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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/nouscom/security/nouscom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nouscom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nouscom/llms/nouscom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nouscom-llms.txt
- group: company
  title: ''
  type: Website
  url: https://nouscom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nouscom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nouscom-ag/
coverage:
  checked: '2026-08-26'
  detail: Nouscom AG is a clinical-stage biotech whose product is a cancer immunotherapy, not software — it has no API host at all (api./dev./developer./docs./portal.nouscom.com are NXDOMAIN), its only public repository is R analysis code for the NOUS-209 Lynch Syndrome study, and its corporate WordPress site sits behind a SiteGround robot challenge that answers HTTP 202 to every path including /openapi.json.
  evidence:
  - status: 0
    url: https://api.nouscom.com/openapi.json
  - status: 202
    url: https://nouscom.com/openapi.json
  - status: 202
    url: https://nouscom.com/.well-known/agent-card.json
  - status: 200
    url: https://github.com/Nouscom
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Nouscom AG is a private, clinical-stage immuno-oncology company developing next-generation neoantigen-targeted cancer immunotherapies, founded in 2015 by Riccardo Cortese and Alfredo Nicosia, with headquarters in Basel, Switzerland and research and manufacturing operations in Rome, Italy. Its proprietary viral vector platform — great ape adenovirus and MVA vectors able to encode large neoantigen payloads together with other immunomodulators — is used to build both off-the-shelf and personalized cancer vaccines. The lead program, NOUS-209, targets 209 shared frameshift neoantigens for cancer interception in Lynch Syndrome carriers and for the treatment of dMMR/MSI metastatic colorectal cancer in combination with pembrolizumab; its second clinical program, NOUS-PEV, is a personalized immunotherapy for advanced solid tumors. Nouscom raised an oversubscribed EUR 67.5 million Series C in November 2023, co-led by Andera Partners, Bpifrance (InnoBio 2) and M Ventures. Nouscom is a
  therapeutics developer, not a software vendor: it publishes no public API, developer portal, SDK or machine-readable API contract, and is profiled here as an identity-only record.'
layout: provider
modified: '2026-08-26'
name: Nouscom
nav: Providers
network: true
overview: Nouscom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immuno-Oncology, Pharmaceuticals, and Life Sciences.
random_paper: 12
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - italy-southern-europe
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nouscom/nouscom-2026-09-02T150806.png
security:
- kind: domain-security
  name: Nouscom Domain Security
  slug: nouscom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nouscom
tags:
- Company
- Biotechnology
- Immuno-Oncology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Cancer Immunotherapy
- Switzerland
- Italy
- Private Company
website: https://nouscom.com/
---

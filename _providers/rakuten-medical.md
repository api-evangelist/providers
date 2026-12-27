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
    mcp_server: platform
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rakuten-medical/security/rakuten-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakuten-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rakuten-medical/llms/rakuten-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rakuten-medical-llms.txt
- group: company
  title: ''
  type: Website
  url: https://rakuten-med.com/us/
- group: company
  title: ''
  type: About
  url: https://rakuten-med.com/us/about/
- group: company
  title: ''
  type: Blog
  url: https://rakuten-med.com/us/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://rakuten-med.com/us/feed/
- group: company
  title: ''
  type: News
  url: https://rakuten-med.com/us/news/press-releases/
- group: operate
  title: ''
  type: Support
  url: https://rakuten-med.com/us/contact/
- group: company
  title: ''
  type: Careers
  url: https://rakuten-med.com/us/recruitment/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rakuten-med.com/us/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rakuten-medical/
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/rakuten-medical_stock/
- group: other
  href: https://artifacts.apis.io/rakuten-medical/privacy/rakuten-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rakuten-medical-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Rakuten Medical is a clinical-stage biotechnology company whose product is a drug-device cancer therapy (an IRDye 700DX antibody conjugate plus a 690nm laser), sold to hospitals and regulated by PMDA and FDA rather than integrated by developers; its only web property is a WordPress corporate site, and the sole non-www host that resolves, portal.rakuten-med.com, is an F5 BIG-IP employee VPN that answers 200 with the same HTML logout page for every path.
  evidence:
  - status: 404
    url: https://rakuten-med.com/us/openapi.json
  - status: 404
    url: https://rakuten-med.com/us/.well-known/api-catalog
  - status: 404
    url: https://rakuten-med.com/us/.well-known/agent-card.json
  - status: 404
    url: https://rakuten-med.com/us/llms.txt
  - status: 404
    url: https://rakuten-med.com/us/developers
  - status: 200
    url: https://portal.rakuten-med.com/.well-known/agent-card.json
  - status: 200
    url: https://rakuten-med.com/us/pipeline/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Rakuten Medical, Inc. is a global biotechnology company headquartered in San Diego, California, developing precision, cell-targeting investigational cancer therapies on its proprietary Alluminox platform — a drug-device combination pairing an IRDye 700DX light-activated dye conjugated to a cell-targeting antibody with local illumination by 690nm red light. Founded in 2010 as Aspyrian Therapeutics and renamed following investment from Rakuten Group, the company operates in the United States, Japan, Taiwan, Switzerland and India. Its lead asset ASP-1929, an EGFR-targeting antibody-dye conjugate, received marketing approval in Japan in 2021 as Akalux for unresectable locally advanced or recurrent head and neck cancer and is in global Phase 3 development alone and in combination with anti-PD-1 therapy; RM-1995 and RM-0256 follow in earlier-stage programs. As a clinical-stage therapeutics and drug-device company, Rakuten Medical publishes no public developer API, SDK, webhook, or
  machine-readable specification; this profile captures its corporate identity and public web properties in the API Evangelist network.
image: https://rakuten-med.com/us/wp-content/uploads/sites/6/2021/02/RakutenMedical_KV.png
layout: provider
mcp_servers:
- description: Remote MCP server at rakuten-med.com over HTTP.
  name: Rakuten Medical MCP Server
  slug: rakuten-medical
modified: '2026-08-05'
name: Rakuten Medical
nav: Providers
network: true
overview: 'Rakuten Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Healthcare.


  Rakuten Medical''s developer surface includes engineering blog, product news, support, and 10 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 53.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.2
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rakuten-medical/rakuten-medical-2026-09-02T152831.png
security:
- kind: domain-security
  name: Rakuten Medical Domain Security
  slug: rakuten-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rakuten-medical
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Healthcare
- Life Sciences
- Photoimmunotherapy
- Medical Devices
- Clinical Trials
- Cancer
website: https://rakuten-med.com/us/
---

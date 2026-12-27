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
  href: https://artifacts.apis.io/corsair-pharma/security/corsair-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corsair-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corsairpharma.com/
- group: company
  title: ''
  type: Blog
  url: https://www.corsairpharma.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.corsairpharma.com/blog-feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corsairpharma.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corsairpharma.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/corsair-pharma/terms/corsair-pharma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corsair-pharma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corsair-pharma/privacy/corsair-pharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corsair-pharma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corsair-pharma/eligibility/corsair-pharma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corsair-pharma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corsair-pharma/ai-preferences/corsair-pharma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corsair-pharma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corsair-pharma/data-license/corsair-pharma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corsair-pharma-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Corsair Pharma is a clinical-stage drug developer whose entire web presence is a five-page Wix marketing site (home, news, team, privacy-policy, terms-of-use) with no developer, API, docs or partner section; the live host additionally answers every path with a SiteGround "Robot Challenge Screen" (HTTP 202), so the page inventory and the absence of any /.well-known document were confirmed from Wayback Machine captures instead.
  evidence:
  - status: 202
    url: https://www.corsairpharma.com/
  - status: 202
    url: https://www.corsairpharma.com/openapi.json
  - status: 404
    url: http://web.archive.org/web/2025id_/https://www.corsairpharma.com/developers
  - status: 404
    url: https://web.archive.org/web/20240405094716/https://www.corsairpharma.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/corsairpharma
  - status: 404
    url: https://pypi.org/pypi/corsair-pharma/json
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: 'Corsair Pharma, Inc. is a privately held clinical-stage biopharmaceutical company developing proprietary prodrugs of treprostinil for the treatment of pulmonary arterial hypertension (PAH). Its lead program, the TRX-248 transdermal system, is an investigational once-daily patch that delivers an inactive treprostinil prodrug across the skin for conversion to active drug in the liver, aiming to combine the efficacy and titration profile of parenteral prostacyclin therapy with non-invasive once-daily dosing. The company completed its preclinical program, announced positive Phase 1 results for TRX-248 in June 2026, closed a $23M Series B led by New Rhein Healthcare Investors, and has entered a strategic collaboration with United Therapeutics to advance novel treprostinil prodrugs. Corsair Pharma is a drug developer, not a software vendor: its public web presence is a five-page marketing and investor-news site with no developer program, API, SDK, or machine-readable specification
  of any kind.'
image: https://static.wixstatic.com/media/eb8f76_be22d65dbdb84f7dbd3bae3f30cf754e~mv2.png
layout: provider
modified: '2026-08-11'
name: Corsair Pharma
nav: Providers
network: true
overview: 'Corsair Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Drug Development.


  Corsair Pharma''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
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
screenshot: https://apis.io/screenshots/corsair-pharma/corsair-pharma-2026-09-02T145146.png
security:
- kind: domain-security
  name: Corsair Pharma Domain Security
  slug: corsair-pharma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corsair-pharma
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Drug Development
- Clinical Trials
- Pulmonary Arterial Hypertension
- Transdermal Delivery
website: https://www.corsairpharma.com/
---

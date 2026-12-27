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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://aegletherapeutics.com/
- group: company
  title: ''
  type: About
  url: https://aegletherapeutics.com/company/
- group: operate
  title: ''
  type: Contact
  url: https://aegletherapeutics.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://aegletherapeutics.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aegletherapeutics.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aegletherapeutics
- group: auth
  href: https://artifacts.apis.io/aegle-therapeutics/security/aegle-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aegle-therapeutics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aegle-therapeutics/well-known/aegle-therapeutics-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/aegle-therapeutics-robots.txt
- group: agent
  href: https://artifacts.apis.io/aegle-therapeutics/llms/aegle-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aegle-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/aegle-therapeutics/privacy/aegle-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aegle-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-09-09'
  detail: Aegle Therapeutics is a clinical-stage extracellular-vesicle drug developer whose entire public surface is a seven-page WordPress marketing site (home, company, EV therapy, pipeline, news, contact, policies) — its sitemap lists no developer, API, docs or pricing page, and the only machine-readable endpoint on the domain is the site's own /wp-json/ CMS route, which returns 401 rest_authentication_error to anonymous callers.
  evidence:
  - status: 200
    url: https://aegletherapeutics.com/page-sitemap.xml
  - status: 404
    url: https://aegletherapeutics.com/openapi.json
  - status: 404
    url: https://aegletherapeutics.com/llms.txt
  - status: 404
    url: https://aegletherapeutics.com/.well-known/agent-card.json
  - status: 401
    url: https://aegletherapeutics.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-09-09'
description: Aegle Therapeutics Corporation is a privately held, clinical-stage regenerative medicine company developing extracellular vesicle (EV) therapy — a cell-free therapeutic composite of EVs, including exosomes, isolated from allogeneic bone marrow-derived mesenchymal stem cells using its proprietary EV harvesting technology. Its lead candidate, AGLE-102, is in a Phase 1/2 clinical study for Recessive Dystrophic Epidermolysis Bullosa (RDEB) and other severe dermatological disorders with significant unmet medical need. The company publishes a seven-page WordPress marketing site and no developer program, API, SDK or machine-readable specification of any kind.
image: https://cdn.aegletherapeutics.com/app/uploads/2023/01/cropped-aegle-icon-1-270x270.png
layout: provider
modified: '2026-09-09'
name: Aegle Therapeutics
nav: Providers
network: true
overview: Aegle Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Regenerative Medicine, and Clinical Stage.
random_paper: 12
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.47
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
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
screenshot: https://apis.io/screenshots/aegle-therapeutics/aegle-therapeutics-2026-10-11T092911.png
security:
- kind: domain-security
  name: Aegle Therapeutics Domain Security
  slug: aegle-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aegle-therapeutics
tags:
- Company
- Biotechnology
- Life Sciences
- Regenerative Medicine
- Clinical Stage
- Pharmaceuticals
- Rare Disease
- Health
website: https://aegletherapeutics.com/
---

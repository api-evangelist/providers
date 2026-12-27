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
- group: agent
  href: https://artifacts.apis.io/adicet-bio/llms/adicet-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adicet-bio-llms.txt
- group: auth
  href: https://artifacts.apis.io/adicet-bio/security/adicet-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adicet-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adicetbio.com/
- group: company
  title: ''
  type: About
  url: https://www.adicetbio.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.adicetbio.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adicetbio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adicetbio.com/privacy/
- group: company
  title: ''
  type: Careers
  url: https://www.adicetbio.com/careers/openings/
- group: commercial
  href: https://artifacts.apis.io/adicet-bio/terms/adicet-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adicet-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adicet-bio/privacy/adicet-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adicet-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adicet-bio/eligibility/adicet-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adicet-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adicet-bio/ai-preferences/adicet-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adicet-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adicet-bio/data-license/adicet-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adicet-bio-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: Adicet Bio is a clinical-stage cell-therapy biotech — its products are investigational gamma delta CAR T cell therapies, not software — and its entire public surface is a nine-page corporate marketing site plus a vendor-hosted investor relations portal; every OpenAPI, Swagger, GraphQL, MCP, agent-card and /.well-known/ path probed on adicetbio.com, www.adicetbio.com and investor.adicetbio.com returned 404, 301 or 403, and the site contains no developer, API, docs or integrations link anywhere in its navigation.
  evidence:
  - status: 404
    url: https://www.adicetbio.com/openapi.json
  - status: 404
    url: https://www.adicetbio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.adicetbio.com/llms.txt
  - status: 404
    url: https://www.adicetbio.com/graphql
  - status: 200
    url: https://www.adicetbio.com/
  reason: not-a-software-company
  state: none
created: '2026-09-07'
description: 'Adicet Bio, Inc. (Nasdaq: ACET) is a clinical-stage biotechnology company with offices in Redwood City, California and Boston, Massachusetts, discovering and developing allogeneic "off-the-shelf" gamma delta T cell therapies engineered with chimeric antigen receptors (CARs) for autoimmune disease and cancer. Its lead candidate, prulacabtagene leucel (prula-cel), is an anti-CD20 gamma delta CAR T cell therapy in development for B cell-mediated autoimmune diseases, alongside ADI-212 for metastatic castration-resistant prostate cancer. Adicet publishes a corporate website covering its science platform, clinical pipeline, leadership and careers, plus a vendor-hosted investor relations portal. It operates no public developer program, API, SDK, or machine-readable interface of any kind; this profile records that absence rather than an API surface.'
image: https://www.adicetbio.com/themes/default/images/logo.svg
layout: provider
modified: '2026-09-07'
name: Adicet Bio
nav: Providers
network: true
overview: 'Adicet Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Cell Therapy, and Immunotherapy.


  Adicet Bio''s developer surface includes support and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adicet-bio/adicet-bio-2026-10-11T092800.png
security:
- kind: domain-security
  name: Adicet Bio Domain Security
  slug: adicet-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adicet-bio
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Therapy
- Immunotherapy
- Oncology
- Autoimmune
- Clinical Trials
- Pharmaceuticals
website: https://www.adicetbio.com/
---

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
  href: https://artifacts.apis.io/rgenix/security/rgenix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rgenix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inspirna.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inspirna.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inspirna.com/terms-of-use/
- group: other
  href: https://artifacts.apis.io/rgenix/privacy/rgenix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rgenix-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/rgenix/terms/rgenix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rgenix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rgenix/eligibility/rgenix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rgenix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rgenix/data-license/rgenix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rgenix-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Rgenix is a clinical-stage oncology drug developer that renamed itself Inspirna in September 2021; rgenix.com now 301s to an unresponsive www.rgenix.com, and the live corporate site inspirna.com is a WordPress marketing site (company/science/pipeline/patients/careers/news) with no developer section, no GitHub organization, and a 404 on every contract-discovery path.
  evidence:
  - status: 404
    url: https://inspirna.com/openapi.json
  - status: 404
    url: https://inspirna.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/inspirna
  - status: 301
    url: http://rgenix.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Rgenix, Inc. is a clinical-stage biopharmaceutical company founded by scientists from The Rockefeller University to discover and develop first-in-class small molecules and biologics against previously undruggable drivers of cancer metastasis, using its proprietary RNA-DRIVEr target-discovery platform. Its programs include ompenaclid (RGX-202), an oral SLC6A8/creatine-transporter inhibitor in Phase 2 for RAS-mutant colorectal cancer, abequolixron (RGX-104), an oral LXR agonist in Phase 1b/2, and RGX-019-MMAE, a MERTK-targeting antibody-drug conjugate. The company changed its corporate name from Rgenix to Inspirna in September 2021 and operates from Long Island City, New York. It is a therapeutics developer with no public API, developer program, or machine-readable interface.
layout: provider
modified: '2026-08-26'
name: Rgenix
nav: Providers
network: true
overview: Rgenix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Drug Discovery.
random_paper: 13
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rgenix/rgenix-2026-10-11T125228.png
security:
- kind: domain-security
  name: Rgenix Domain Security
  slug: rgenix-domain-security
  summary_line: TLSv1.3
slug: rgenix
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Drug Discovery
- Clinical Trials
- Life Sciences
website: https://inspirna.com/
---

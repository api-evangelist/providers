---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - x-api-posture
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.parsebiosciences.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parsebiosciences.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.parsebiosciences.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.trailmaker.parsebiosciences.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parsebiosciences.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parsebiosciences.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parse-biosciences
- group: design
  href: https://artifacts.apis.io/parse-biosciences/conformance/parse-biosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parse-biosciences-conformance.yml
- group: design
  href: https://artifacts.apis.io/parse-biosciences/conventions/parse-biosciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parse-biosciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/parse-biosciences/lifecycle/parse-biosciences-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parse-biosciences-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/parse-biosciences/packages/parse-biosciences-packages.yml
  title: ''
  type: Packages
  url: packages/parse-biosciences-packages.yml
- group: commercial
  href: https://artifacts.apis.io/parse-biosciences/plans/parse-biosciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parse-biosciences-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parse-biosciences/rate-limits/parse-biosciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parse-biosciences-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/parse-biosciences/llms/parse-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parse-biosciences-llms.txt
- group: auth
  href: https://artifacts.apis.io/parse-biosciences/security/parse-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parse-biosciences-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/parse-biosciences/terms/parse-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parse-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parse-biosciences/privacy/parse-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parse-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parse-biosciences/eligibility/parse-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parse-biosciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parse-biosciences/ai-preferences/parse-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parse-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parse-biosciences/data-license/parse-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parse-biosciences-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Trailmaker's backend at api.app.trailmaker.parsebiosciences.com is live and answers every anonymous route with 401 "The request does not contain an authentication token.", and the only documentation Parse publishes for it is a Zendesk Help Center of end-user guides that assume a signed-in Trailmaker tenant — there is no public API reference, no spec at any discovery path, and the FASTQ upload token is minted inside the signed-in app.
  evidence:
  - status: 401
    url: https://api.app.trailmaker.parsebiosciences.com/v2/experiments/examples
  - status: 404
    url: https://api.app.trailmaker.parsebiosciences.com/v2/openapi.json
  - status: 404
    url: https://app.trailmaker.parsebiosciences.com/openapi.json
  - status: 403
    url: https://support.parsebiosciences.com/hc/en-us
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Parse Biosciences is a Seattle-based life-sciences company that makes Evercode, a split-pool combinatorial barcoding chemistry for single cell and single nuclei RNA sequencing that runs on standard lab equipment rather than a dedicated microfluidics instrument. Its product line spans Evercode WT Mini, WT, WT Mega and WT Penta whole transcriptome kits, Evercode TCR and BCR immune profiling, Evercode Fixation, Evercode WT FFPE, Gene Select and CRISPR Detect, alongside a GigaLab sequencing service for 10M+ cell projects. Data analysis is delivered through Trailmaker, a cloud application that takes Evercode FASTQ files through a pipeline and into interactive downstream analysis. Parse publishes no public developer API, SDK, or machine-readable API contract; Trailmaker is an end-user web application whose backend is authenticated with AWS Cognito and undocumented outside the product.
image: https://www.parsebiosciences.com/wp-content/uploads/2024/02/parsebio-home.png
layout: provider
modified: '2026-08-26'
name: Parse Biosciences
nav: Providers
network: true
overview: 'Parse Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Genomics, and Single-Cell Sequencing.


  Parse Biosciences'' developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Parse Biosciences Plans Pricing
  plan_count: 0
  slug: parse-biosciences-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Parse Biosciences Rate Limits
  slug: parse-biosciences-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parse-biosciences/parse-biosciences-2026-09-02T150911.png
security:
- kind: authentication
  name: Parse Biosciences Authentication
  slug: parse-biosciences-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Parse Biosciences Domain Security
  slug: parse-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parse-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Genomics
- Single-Cell Sequencing
- Bioinformatics
- Scientific Software
- Data Analysis
- Laboratory
- Research
website: https://www.parsebiosciences.com/
---

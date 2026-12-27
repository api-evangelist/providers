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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/elucidata2/cli/elucidata2-cli.yml
  title: ''
  type: CLI
  url: cli/elucidata2-cli.yml
- group: operate
  href: https://artifacts.apis.io/elucidata2/changelog/elucidata2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elucidata2-changelog.yml
- group: design
  href: https://artifacts.apis.io/elucidata2/conformance/elucidata2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elucidata2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elucidata2/llms/elucidata2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elucidata2-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elucidata.io/terms-of-service-11-10-2022
- group: auth
  title: ''
  type: Security
  url: https://www.elucidata.io/polly/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elucidata.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elucidata.io/polly/platform/pricing-plans
- group: other
  title: ''
  type: Leadership
  url: https://www.elucidata.io/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.elucidata.io/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elucidata.io/polly-python/Getting%20Started.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elucidata.io/
- group: other
  href: https://artifacts.apis.io/elucidata2/hosts/elucidata2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/elucidata2-hosts.yml
- group: other
  href: https://artifacts.apis.io/elucidata2/vendors/elucidata2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/elucidata2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elucidata2/security/elucidata2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elucidata2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elucidata.io/
coverage:
  checked: '2026-12-21'
  detail: Docs at https://docs.elucidata.io return HTML and 404 for typical spec URLs (e.g., /openapi.json).
  evidence:
  - status: 404
    url: https://docs.elucidata.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Elucidata provides a multi‑modal data platform called Polly that harmonizes and curates biomedical datasets—including single‑cell RNA‑seq, proteomics, spatial transcriptomics, and more—into analysis‑ready formats for target identification, biomarker discovery, and patient stratification. The platform is offered to life‑science organizations such as biopharma R&D teams, precision‑medicine diagnostics groups, and translational research programs, with deployment options on cloud, on‑premise, or hybrid environments.
image: https://cdn.prod.website-files.com/61e5670dd964f785433722b9/6895ca12ca6a9a503f2cf022_Elucidata%20Meta%20Image%207.png
layout: provider
modified: '2026-12-01'
name: Elucidata2
nav: Providers
network: true
overview: 'Elucidata2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biomedical Data, Target Identification, Biopharma R&D, Precision Medicine, and Data Harmonization.


  Elucidata2''s developer surface includes CLI, changelog, pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 22.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.6
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elucidata2 Domain Security
  slug: elucidata2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elucidata2
tags:
- Biomedical Data
- Target Identification
- Biopharma R&D
- Precision Medicine
- Data Harmonization
- AI Platforms
website: https://www.elucidata.io/
---

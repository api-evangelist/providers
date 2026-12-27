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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.artivabio.com/feed/
- group: agent
  href: https://artifacts.apis.io/artiva/llms/artiva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artiva-llms.txt
- group: other
  href: https://artifacts.apis.io/artiva/hosts/artiva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artiva-hosts.yml
- group: other
  href: https://artifacts.apis.io/artiva/vendors/artiva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artiva-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.artivabio.com/leadership/
- group: auth
  href: https://artifacts.apis.io/artiva/security/artiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artivabio.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.artivabio.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.artivabio.com/careers/
- group: company
  title: ''
  type: News
  url: https://www.artivabio.com/news/
- group: company
  title: ''
  type: Investors
  url: https://investors.artivabio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artivabio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artivabio.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/artiva/terms/artiva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artiva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artiva/privacy/artiva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artiva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artiva/eligibility/artiva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artiva-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/artiva/data-license/artiva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artiva-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the company's domains.
  evidence:
  - status: 0
    url: https://api.artivabio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Artiva Biotherapeutics is a clinical‑stage biotechnology company focused on developing natural killer (NK) cell‑based therapies for autoimmune diseases and cancers. Their lead candidate AlloNK® is an off‑the‑shelf, allogeneic NK cell therapy evaluated in combination with B‑cell‑targeted antibodies, aiming to provide safe, scalable treatments accessible to patients worldwide.
layout: provider
modified: '2026-10-06'
name: Artiva
nav: Providers
network: true
overview: 'Artiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Biopharma, Cell Therapy, Autoimmune Diseases, and Oncology.


  Artiva''s developer surface includes product news and 16 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 14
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artiva/artiva-2026-10-11T100429.png
security:
- kind: domain-security
  name: Artiva Domain Security
  slug: artiva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artiva
tags:
- Biotechnology
- Biopharma
- Cell Therapy
- Autoimmune Diseases
- Oncology
website: https://www.artivabio.com/
---

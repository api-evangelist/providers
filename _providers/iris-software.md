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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Our guides cover a wide range of topics; from legislation to software specific advice, there's something to benefit every business.
  name: Guides
  slug: guides
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iris-software/llms/iris-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iris-software-llms.txt
- group: agent
  href: https://artifacts.apis.io/iris-software/well-known/iris-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iris-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/iris-software/hosts/iris-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iris-software-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.iris.co.uk/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.iris.co.uk/guides/
- group: auth
  href: https://artifacts.apis.io/iris-software/security/iris-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iris-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iris.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.iris.co.uk/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iris.co.uk/legal/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iris.co.uk/legal/website-terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.iris.co.uk/
- group: commercial
  href: https://artifacts.apis.io/iris-software/terms/iris-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iris-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iris-software/privacy/iris-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iris-software-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/iris-software/data-license/iris-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iris-software-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Public documentation pages exist (e.g., Guides) but no OpenAPI, AsyncAPI, GraphQL SDL, or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://api.co.uk/openapi.json
  - status: 404
    url: https://www.iris.co.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: IRIS Software Group provides business software solutions for mission‑critical tasks across accounting, payroll, HR, education, financials and more. Their AI‑powered platforms help organisations manage finance, human resources, payroll and education operations efficiently, serving customers worldwide.
image: https://www.iris.co.uk/wp-content/uploads/2021/05/IRIS-logo.png
layout: provider
modified: '2026-10-28'
name: IRIS Software Group
nav: Providers
network: true
overview: 'IRIS Software Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Accounting, Payroll, and Human Resources.


  IRIS Software Group''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 17.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iris-software/iris-software-2026-11-03T134036.png
security:
- kind: domain-security
  name: IRIS Software Group Domain Security
  slug: iris-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iris-software
tags:
- Company
- Software
- Accounting
- Payroll
- Human Resources
- Education
website: https://www.iris.co.uk/
---

---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sourcetable/plans/sourcetable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcetable-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sourcetable.com/security
- group: auth
  href: https://artifacts.apis.io/sourcetable/security/sourcetable-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sourcetable-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sourcetable/conformance/sourcetable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcetable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sourcetable/llms/sourcetable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcetable-llms.txt
- group: other
  href: https://artifacts.apis.io/sourcetable/hosts/sourcetable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sourcetable-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcetable.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcetable.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcetable.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sourcetable.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sourcetable.com/docs/getting-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sourcetable
- group: auth
  href: https://artifacts.apis.io/sourcetable/security/sourcetable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sourcetable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sourcetable/security/sourcetable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourcetable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sourcetable/security/sourcetable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcetable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcetable.com
coverage:
  checked: '2026-12-22'
  detail: Sourcetable offers a SaaS product with no public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://sourcetable.com
  reason: tenant-only
  state: none
created: '2026-12-22'
description: Sourcetable provides an AI‑powered spreadsheet platform that combines a traditional spreadsheet interface with large‑language‑model assistance. Users can analyze data, build financial models, generate Excel templates, create charts and reports, and automate tasks using natural‑language prompts. The service targets business analysts, finance professionals, and anyone needing smart data manipulation within a familiar spreadsheet environment.
image: https://sourcetable.com/img/pixelated-meta.png
layout: provider
modified: '2026-12-22'
name: Sourcetable
nav: Providers
network: true
overview: 'Sourcetable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spreadsheets, Data Analytics, Artificial Intelligence, Finance, and Marketing.


  Sourcetable''s developer surface includes pricing, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Sourcetable Plans Pricing
  plan_count: 3
  slug: sourcetable-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 18.4
      score: 31.0
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sourcetable Domain Security
  slug: sourcetable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sourcetable Vulnerability Disclosure
  slug: sourcetable-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sourcetable Trust Center
  slug: sourcetable-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: sourcetable
tags:
- Spreadsheets
- Data Analytics
- Artificial Intelligence
- Finance
- Marketing
- E-Commerce
- Scientific Research
- Education
website: https://sourcetable.com
---

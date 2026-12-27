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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.praisidio.com/security/
- group: agent
  href: https://artifacts.apis.io/praisidio/llms/praisidio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praisidio-llms.txt
- group: other
  href: https://artifacts.apis.io/praisidio/hosts/praisidio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/praisidio-hosts.yml
- group: other
  href: https://artifacts.apis.io/praisidio/vendors/praisidio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/praisidio-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.praisidio.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praisidio.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/praisidio
- group: auth
  href: https://artifacts.apis.io/praisidio/security/praisidio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/praisidio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/praisidio/security/praisidio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praisidio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/praisidio/security/praisidio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praisidio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praisidio.com/
coverage:
  checked: '2026-12-20'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.praisidio.com/openapi.json
  - status: 404
    url: https://www.praisidio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Praisidio provides unified workforce data solutions powered by AI, enabling HR and operations teams to effortlessly generate reports, analytics, and workflows. Their platform integrates with ADP Workforce Now and other HR systems, offering org charts, compliance tools, and benchmark insights. Praisidio aims to simplify people data operations, delivering quick ROI and supporting data‑driven decision making across payroll, benefits, talent acquisition, and performance management.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/tRw8ZWUg7If9Z1WNvJaBiUgKVre2/social-images/social-1785091354627-Screen_Shot_2024-02-05_at_8.39.57_PM.webp
layout: provider
modified: '2026-12-19'
name: Praisidio
nav: Providers
network: true
overview: Praisidio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Workforce, Artificial Intelligence, Data Analytics, and Integration.
random_paper: 4
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 18.8
      score: 21.2
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Praisidio Domain Security
  slug: praisidio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Praisidio Vulnerability Disclosure
  slug: praisidio-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Praisidio Trust Center
  slug: praisidio-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: praisidio
tags:
- Human Resources
- Workforce
- Artificial Intelligence
- Data Analytics
- Integration
website: https://www.praisidio.com/
---

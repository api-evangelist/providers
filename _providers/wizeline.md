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
api_count: 1
apis:
- description: Documentation for Wizeline's WizeMedia Suite, covering AI-driven media workflows across industries.
  name: WizeMedia Suite API
  slug: wizemedia-suite-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.wizeline.ai/legal/security-and-compliance/
- group: auth
  href: https://artifacts.apis.io/wizeline/security/wizeline-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wizeline-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wizeline/llms/wizeline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wizeline-llms.txt
- group: other
  href: https://artifacts.apis.io/wizeline/hosts/wizeline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wizeline-hosts.yml
- group: other
  href: https://artifacts.apis.io/wizeline/vendors/wizeline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wizeline-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wizeline.ai/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wizeline.ai/legal/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.wizeline.ai/leadership/
- group: auth
  href: https://artifacts.apis.io/wizeline/security/wizeline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wizeline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wizeline/security/wizeline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wizeline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wizeline/security/wizeline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizeline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wizeline.ai
coverage:
  checked: '2026-12-18'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.wizeline.ai/wize-media-suite/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Wizeline is a nearshoring AI engineering and software development consultancy that partners with enterprises to build agentic AI solutions across industries such as media, finance, healthcare, and retail. They offer services ranging from AI‑driven product development, workflow automation, and marketing personalization to full‑stack software engineering, leveraging applied AI to accelerate digital transformation.
image: https://www.wizeline.ai/wp-content/uploads/2025/10/arrowR.svg
layout: provider
modified: '2026-12-17'
name: Wizeline
nav: Providers
network: true
overview: Wizeline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Nearshoring, Software Development, and Consulting.
random_paper: 31
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wizeline Domain Security
  slug: wizeline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wizeline Vulnerability Disclosure
  slug: wizeline-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Wizeline Trust Center
  slug: wizeline-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: wizeline
tags:
- Artificial Intelligence
- Nearshoring
- Software Development
- Consulting
website: https://www.wizeline.ai
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://workerbase.com
- group: commercial
  title: ''
  type: Pricing
  url: https://workerbase.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://workerbase.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workerbase.com/en/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://workerbase.com/en/security
- group: auth
  title: ''
  type: Compliance
  url: https://workerbase.com/en/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workerbase
- group: operate
  title: ''
  type: Support
  url: https://workerbase.zendesk.com/hc/en-us
- group: build
  href: https://artifacts.apis.io/workerbase/packages/workerbase-packages.yml
  title: ''
  type: Packages
  url: packages/workerbase-packages.yml
- group: build
  href: https://artifacts.apis.io/workerbase/packages/workerbase-packages.yml
  title: ''
  type: SDKs
  url: packages/workerbase-packages.yml
- group: agent
  href: https://artifacts.apis.io/workerbase/mcp/workerbase-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workerbase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workerbase/llms/workerbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workerbase-llms.txt
- group: design
  href: https://artifacts.apis.io/workerbase/conformance/workerbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workerbase-conformance.yml
- group: auth
  href: https://artifacts.apis.io/workerbase/authentication/workerbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workerbase-authentication.yml
- group: design
  href: https://artifacts.apis.io/workerbase/conventions/workerbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workerbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/workerbase/data-model/workerbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workerbase-data-model.yml
- group: auth
  href: https://artifacts.apis.io/workerbase/security/workerbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workerbase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workerbase/security/workerbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workerbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workerbase/security/workerbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workerbase-domain-security.yml
- group: other
  href: https://artifacts.apis.io/workerbase/privacy/workerbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workerbase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workerbase/compliance/workerbase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workerbase-compliance.yml
created: '2026-07-17'
description: Workerbase is a Munich-based connected-worker platform — a frontline execution layer for manufacturing that bridges ERP/MES planning and shopfloor operations with digital work instructions, dynamic task orchestration, quality and maintenance workflows, material logistics, an industrial smartwatch, and AI agents for the shopfloor. Its per-tenant platform API is reachable through a first-party JavaScript SDK and Node-RED nodes published on npm, covering tasks, users, roles, skills, locations, media, databases, connectors, and functions; customer documentation lives in a login-gated help center.
image: https://avatars.githubusercontent.com/u/28139586?v=4
layout: provider
modified: '2026-07-21'
name: Workerbase
nav: Providers
network: true
overview: 'Workerbase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Connected Worker, Frontline Operations, and Digital Work Instructions.


  Workerbase''s developer surface includes pricing, engineering blog, support, authentication, and 17 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/workerbase/workerbase-2026-09-02T170931.png
security:
- kind: authentication
  name: Workerbase Authentication
  slug: workerbase-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Workerbase Domain Security
  slug: workerbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Workerbase Vulnerability Disclosure
  slug: workerbase-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Workerbase Trust Center
  slug: workerbase-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: workerbase
tags:
- Company
- Manufacturing
- Connected Worker
- Frontline Operations
- Digital Work Instructions
- Quality Management
- Maintenance
- Industrial IoT
website: https://workerbase.com
---

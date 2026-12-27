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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.lexcheck.com/platform/security
- group: design
  href: https://artifacts.apis.io/lexcheck/conformance/lexcheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexcheck-conformance.yml
- group: other
  href: https://artifacts.apis.io/lexcheck/hosts/lexcheck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexcheck-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexcheck/vendors/lexcheck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexcheck-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lexcheck.com/platform/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.lexcheck.com/company/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LexCheck
- group: auth
  href: https://artifacts.apis.io/lexcheck/security/lexcheck-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lexcheck-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lexcheck/security/lexcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexcheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexcheck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lexcheck.com/platform/technology
- group: company
  title: ''
  type: Blog
  url: https://blog.lexcheck.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexcheck.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lexcheck.com/terms-of-service
coverage:
  checked: '2026-12-06'
  detail: Documentation pages are rendered via Webflow JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.lexcheck.com/platform/technology
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: LexCheck provides AI-powered contract review software that automates redlining, insights, and negotiation support directly within Microsoft Word. The platform offers a Copilot for instant contract analysis, a playbook builder, and integrations that accelerate deal closing while reducing legal costs. Serving enterprise legal teams, LexCheck emphasizes security, compliance, and rapid implementation to streamline contract workflows.
image: https://cdn.prod.website-files.com/63eb597f8a6e103da0690e67/654e6fcbcdd53ee2a209d98c_LexCheck-Contract-Acceleration-Intelligence-AI.jpg
layout: provider
modified: '2026-12-05'
name: LexCheck
nav: Providers
network: true
overview: 'LexCheck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Contract Review, and Software-as-a-Service.


  LexCheck''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 17.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 18.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexcheck/lexcheck-2026-12-08T224513.png
security:
- kind: domain-security
  name: LexCheck Domain Security
  slug: lexcheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LexCheck Trust Center
  slug: lexcheck-trust-center
  summary_line: SOC 2, GDPR
slug: lexcheck
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Contract Review
- Software-as-a-Service
website: https://www.lexcheck.com/
---

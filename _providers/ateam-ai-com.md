---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A-Team MCP provides endpoints for building, deploying, and managing AI applications.
  name: A-Team API
  slug: a-team-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ateam-ai-com/hosts/ateam-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ateam-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ateam-ai-com/vendors/ateam-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ateam-ai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ateam-ai-com/packages/ateam-ai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ateam-ai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ateam-ai-com/packages/ateam-ai-com-packages.yml
  title: ''
  type: Packages
  url: packages/ateam-ai-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ateam-ai.com/privacy
- group: auth
  href: https://artifacts.apis.io/ateam-ai-com/security/ateam-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ateam-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ateam-ai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ateam-ai.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://get-started.ateam-ai.com
- group: docs
  title: ''
  type: APIReference
  url: https://get-started.ateam-ai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://get-started.ateam-ai.com
- group: start
  title: ''
  type: SignUp
  url: https://get-started.ateam-ai.com
- group: other
  href: https://artifacts.apis.io/ateam-ai-com/privacy/ateam-ai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ateam-ai-com-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are public but no machine‑readable API specification (OpenAPI/GraphQL/AsyncAPI) could be retrieved.
  evidence:
  - status: 404
    url: https://api.ateam-ai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: A-Team is an AI Application Platform that enables users to design, build, deploy, govern, and operate complete AI-powered applications. It supports multiple large language models including OpenAI, Anthropic, Ollama, and SGLang, and can run in the cloud, on managed services, or on‑premises. The platform offers low‑code skill creation, tool integration, governance policies, and runtime monitoring, allowing enterprises to create AI teams that automate tasks across email, messaging, documents, and more.
image: https://ateam-ai.com/favicon.ico
layout: provider
modified: '2026-11-01'
name: A-Team
nav: Providers
network: true
overview: 'A-Team is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Low-Code, Integration, and Automation.


  A-Team''s developer surface includes documentation, API reference, getting-started guide, signup flow, and 9 more developer resources.'
plans:
- name: A-Team Plans Pricing
  plan_count: 0
  slug: ateam-ai-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: A-Team Rate Limits
  slug: ateam-ai-com-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ateam-ai-com/ateam-ai-com-2026-12-08T193135.png
security:
- kind: authentication
  name: A-Team Authentication
  slug: ateam-ai-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: A-Team Domain Security
  slug: ateam-ai-com-domain-security
  summary_line: TLSv1.3
slug: ateam-ai-com
tags:
- Artificial Intelligence
- Platform
- Low-Code
- Integration
- Automation
- Governance
website: https://ateam-ai.com/
---

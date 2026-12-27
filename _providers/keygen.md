---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Keygen Agentic Access
  operation_count: 63
  slug: keygen-agentic-access
  summary_line: 63 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Binary artifacts attached to releases.
  name: Keygen Artifacts API
  slug: keygen-artifacts-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Hardware components of a machine fingerprint.
  name: Keygen Components API
  slug: keygen-components-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Named feature flags attached to policies and licenses.
  name: Keygen Entitlements API
  slug: keygen-entitlements-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Issue, validate, and manage license keys.
  name: Keygen Licenses API
  slug: keygen-licenses-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Activate and manage node-locked machines.
  name: Keygen Machines API
  slug: keygen-machines-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Licensing rules that govern licenses.
  name: Keygen Policies API
  slug: keygen-policies-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Concurrent processes running on a machine.
  name: Keygen Processes API
  slug: keygen-processes-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Applications being licensed and distributed.
  name: Keygen Products API
  slug: keygen-products-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Distributable, semver-tagged releases.
  name: Keygen Releases API
  slug: keygen-releases-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Authenticate and manage bearer tokens.
  name: Keygen Tokens API
  slug: keygen-tokens-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: End users and license owners.
  name: Keygen Users API
  slug: keygen-users-api
- baseURL: https://api.keygen.sh/v1/accounts/{account}
  baseurl_source: declared
  description: Webhook endpoints and events.
  name: Keygen Webhooks API
  slug: keygen-webhooks-api
artifact_total: 34
collections:
- collection_type: open
  name: Keygen Artifacts API
  slug: open-keygen-artifacts-api
- collection_type: open
  name: Keygen Artifacts Components API
  slug: open-keygen-components-api
- collection_type: open
  name: Keygen Artifacts Entitlements API
  slug: open-keygen-entitlements-api
- collection_type: open
  name: Keygen Artifacts Licenses API
  slug: open-keygen-licenses-api
- collection_type: open
  name: Keygen Artifacts Machines API
  slug: open-keygen-machines-api
- collection_type: open
  name: Keygen Artifacts Policies API
  slug: open-keygen-policies-api
- collection_type: open
  name: Keygen Artifacts Processes API
  slug: open-keygen-processes-api
- collection_type: open
  name: Keygen Artifacts Products API
  slug: open-keygen-products-api
- collection_type: open
  name: Keygen Artifacts Releases API
  slug: open-keygen-releases-api
- collection_type: open
  name: Keygen Artifacts Tokens API
  slug: open-keygen-tokens-api
- collection_type: open
  name: Keygen Artifacts Users API
  slug: open-keygen-users-api
- collection_type: open
  name: Keygen Artifacts Webhooks API
  slug: open-keygen-webhooks-api
- collection_type: open
  name: Keygen API
  slug: open-keygen
common:
- group: other
  href: https://artifacts.apis.io/keygen/capabilities/keygen-capability-edges.yml
  title: Keygen Business Capability Map
  type: CapabilityMap
  url: capabilities/keygen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keygen/agentic-access/keygen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keygen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keygen/security/keygen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keygen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keygen/security/keygen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keygen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keygen/security/keygen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keygen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keygen/authentication/keygen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keygen-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keygen-sh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keygen-sh
- group: company
  title: ''
  type: Website
  url: https://keygen.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://keygen.sh/docs/api/
- group: commercial
  href: https://artifacts.apis.io/keygen/plans/keygen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keygen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keygen/rate-limits/keygen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keygen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keygen/finops/keygen-finops.yml
  title: ''
  type: FinOps
  url: finops/keygen-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://keygen.sh/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/keygen/compliance/keygen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keygen-compliance.yml
created: '2026-07-01'
description: Keygen is a software licensing, entitlements, and distribution API for desktop, on-prem, IoT, and other installed applications. It issues license keys, activates and tracks machines, enforces policy-based entitlements, and distributes releases and artifacts for auto-updates. Keygen ships as the source-available, self-hostable Keygen CE / EE and as the managed Keygen Cloud, exposing a JSON:API interface under api.keygen.sh.
finops:
- has_sources: true
  method: generated
  name: Keygen Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: keygen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keygen.png
layout: provider
modified: '2026-07-01'
name: Keygen
nav: Providers
network: true
overview: 'Keygen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Artifacts API, Components API, Entitlements API, and 9 more. Tagged areas include Software Licensing, Entitlements, License Keys, Machine Activation, and Distribution.


  The Keygen catalog on APIs.io includes 1 Spectral governance ruleset.


  Keygen''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Keygen Plans Pricing
  plan_count: 5
  slug: keygen-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Keygen Rate Limits
  slug: keygen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Keygen API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: keygen-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keygen/keygen-2026-10-11T190416.png
security:
- kind: authentication
  name: Keygen Authentication
  slug: keygen-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Keygen Domain Security
  slug: keygen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Keygen Vulnerability Disclosure
  slug: keygen-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Keygen Trust Center
  slug: keygen-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: keygen
tags:
- Software Licensing
- Entitlements
- License Keys
- Machine Activation
- Distribution
- Auto-Update
website: https://keygen.sh/
---

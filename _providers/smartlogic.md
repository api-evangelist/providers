---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 11.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is available at docs.progress.com but no machine‑readable contract was found.
  name: Progress API
  slug: progress-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/smartlogic/plans/smartlogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartlogic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartlogic/conformance/smartlogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartlogic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartlogic/llms/smartlogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartlogic-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartlogic/well-known/smartlogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartlogic-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartlogic/hosts/smartlogic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartlogic-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartlogic/vendors/smartlogic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartlogic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.progress.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.progress.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.progress.com/accelerated/2021/register
- group: auth
  title: ''
  type: Security
  url: https://www.progress.com/data-connectivity/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.progress.com/sitefinity-cms/try-now/sandbox/expired-link
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.progress.com/legal/privacy-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.progress.com/podio/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.progress.com/company/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.progress.com/moveit/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.progress.com/net/whats-new
- group: docs
  title: ''
  type: Documentation
  url: https://docs.progress.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/progress
- group: auth
  href: https://artifacts.apis.io/smartlogic/security/smartlogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartlogic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartlogic/security/smartlogic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartlogic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smartlogic/security/smartlogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartlogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.progress.com/semaphore
coverage:
  checked: '2026-12-22'
  detail: Documentation at docs.progress.com provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.progress.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Smartlogic provides semantic technology solutions for managing metadata and enabling intelligent data integration across enterprises. Their platform offers tools for taxonomy creation, ontology management, and semantic search, helping organizations to structure and enrich data for better discovery and analytics. The company focuses on delivering AI‑driven knowledge graphs and semantic enrichment services to improve data governance and operational efficiency.
image: https://www.progress.com/images/default-source/social-sharing/semaphore.png?sfvrsn=afc4bb2e_1
layout: provider
modified: '2026-12-21'
name: Smartlogic
nav: Providers
network: true
overview: 'Smartlogic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semantic, Metadata, Artificial Intelligence, and Knowledge Graph.


  Smartlogic''s developer surface includes support, signup flow, sandbox, pricing, getting-started guide, changelog, documentation, and 15 more developer resources.'
plans:
- name: Smartlogic Plans Pricing
  plan_count: 3
  slug: smartlogic-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 32.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smartlogic Domain Security
  slug: smartlogic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smartlogic Vulnerability Disclosure
  slug: smartlogic-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Smartlogic Trust Center
  slug: smartlogic-trust-center
  summary_line: trust center published
slug: smartlogic
tags:
- Company
- Semantic
- Metadata
- Artificial Intelligence
- Knowledge Graph
website: https://www.progress.com/semaphore
---

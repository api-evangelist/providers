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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Agent DVR video surveillance platform, documented at the Agent DVR docs page. No machine‑readable contract was found.
  name: Agent DVR API
  slug: agent-dvr
- description: 'Agent DVR API as documented publicly: 97 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Agent DVR API
  slug: ispyconnect-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/ispyconnect-com/capabilities/ispyconnect-com-capability-edges.yml
  title: Agent DVR Business Capability Map
  type: CapabilityMap
  url: capabilities/ispyconnect-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ispyconnect-com/plans/ispyconnect-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ispyconnect-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ispyconnect-com/rules/ispyconnect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ispyconnect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ispyconnect-com/vocabulary/ispyconnect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ispyconnect-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ispyconnect.com/security-policy
- group: design
  href: https://artifacts.apis.io/ispyconnect-com/conformance/ispyconnect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ispyconnect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ispyconnect-com/llms/ispyconnect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ispyconnect-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ispyconnect-com/well-known/ispyconnect-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispyconnect-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ispyconnect-com/well-known/ispyconnect-com-ispyconnect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispyconnect-com-ispyconnect-security.txt
- group: agent
  href: https://artifacts.apis.io/ispyconnect-com/well-known/ispyconnect-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ispyconnect-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ispyconnect-com/hosts/ispyconnect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ispyconnect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ispyconnect-com/vendors/ispyconnect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ispyconnect-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ispyconnect.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ispyconnect.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ispyconnect.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ispysoftware
- group: docs
  title: ''
  type: Documentation
  url: https://www.ispyconnect.com/docs/agent/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ispyconnect.com/docs/agent/about
- group: auth
  href: https://artifacts.apis.io/ispyconnect-com/security/ispyconnect-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ispyconnect-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ispyconnect-com/security/ispyconnect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ispyconnect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ispyconnect.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation page provides only HTML with no OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.ispyconnect.com/docs/agent/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Agent DVR is a cross‑platform video surveillance application offering free private use and paid plans for businesses. It supports IP cameras, ONVIF, RTSP, USB devices, motion detection, AI integrations, and remote access without port forwarding. Available for Windows, macOS, Linux, Docker, and Raspberry Pi, it provides a web interface and mobile apps for monitoring and managing security camera feeds.
image: https://www.ispyconnect.com/img/graph_image.png
layout: provider
modified: '2026-11-12'
name: Agent DVR
nav: Providers
network: true
overview: 'Agent DVR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Surveillance, Video, Security, Open Source, and Cross-Platform.


  The Agent DVR catalog on APIs.io includes 1 Spectral governance ruleset.


  Agent DVR''s developer surface includes documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Agent DVR Plans Pricing
  plan_count: 3
  slug: ispyconnect-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Agent DVR API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: ispyconnect-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 28.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.47
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ispyconnect-com/ispyconnect-com-2026-12-08T221400.png
security:
- kind: domain-security
  name: Agent DVR Domain Security
  slug: ispyconnect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agent DVR Vulnerability Disclosure
  slug: ispyconnect-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ispyconnect-com
tags:
- Surveillance
- Video
- Security
- Open Source
- Cross-Platform
website: https://www.ispyconnect.com/
---

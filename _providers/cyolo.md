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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cyolo provides secure connectivity for OT and critical infrastructure. The public website does not expose a machine‑readable API contract.
  name: Cyolo Platform API
  slug: cyolo-platform-api
- baseURL: https://deploy.cyolo.io
  baseurl_source: declared
  description: Cyolo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Cyolo API
  slug: cyolo-api
artifact_total: 9
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cyolo.io/
- group: design
  href: https://artifacts.apis.io/cyolo/rules/cyolo-rules.yml
  title: ''
  type: Spectral
  url: rules/cyolo-rules.yml
- group: design
  href: https://artifacts.apis.io/cyolo/json-ld/cyolo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyolo-context.jsonld
- group: design
  href: https://artifacts.apis.io/cyolo/vocabulary/cyolo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyolo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyolo/data-model/cyolo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyolo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cyolo/changelog/cyolo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyolo-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cyolo.io/regulatory-compliance
- group: auth
  href: https://artifacts.apis.io/cyolo/security/cyolo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cyolo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cyolo/authentication/cyolo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyolo-authentication.yml
- group: design
  href: https://artifacts.apis.io/cyolo/conformance/cyolo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyolo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyolo/llms/cyolo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyolo-llms.txt
- group: agent
  href: https://artifacts.apis.io/cyolo/well-known/cyolo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyolo-well-known.yml
- group: build
  href: https://artifacts.apis.io/cyolo/packages/cyolo-packages.yml
  title: ''
  type: SDKs
  url: packages/cyolo-packages.yml
- group: build
  href: https://artifacts.apis.io/cyolo/packages/cyolo-packages.yml
  title: ''
  type: Packages
  url: packages/cyolo-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.cyolo.io/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyolo.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cyolo.io/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cyolo.io/docs/overview-4
- group: auth
  href: https://artifacts.apis.io/cyolo/security/cyolo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyolo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cyolo/security/cyolo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyolo-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cyolo/hosts/cyolo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cyolo-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyolo/vendors/cyolo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cyolo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cyolo/security/cyolo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyolo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyolo.io
- group: company
  title: ''
  type: Blog
  url: https://cyolo.io/blog
coverage:
  checked: '2026-12-21'
  detail: The Cyolo website renders content via JavaScript, preventing automated extraction of a machine‑readable API contract.
  evidence:
  - status: 200
    url: https://cyolo.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Cyolo provides a secure connectivity platform for operational technology (OT) and critical infrastructure. It unifies remote privileged access and zero‑trust micro‑segmentation, delivering a full‑stack solution that protects remote access, simplifies compliance, and enables safe, audited connections across industrial environments. The public website emphasizes security, zero‑trust principles, and a cloud‑native architecture for modern enterprises.
image: https://cyolo.io/img/asset/YXNzZXRzL2N5b2xvLXRoZS1zZWN1cmUtY29ubmVjdGl2aXR5LXBsYXRmb3JtLWZvci1jcml0aWNhbC1pbmZyYXN0cnVjdHVyZS1hbmQtb3QuanBn/cyolo-the-secure-connectivity-platform-for-critical-infrastructure-and-ot.jpg?p=seo_pro_og&s=bec88e6a9a0e613a28ebf55f135eeb25
json_schemas:
- name: PutV1SearchDomainRequest
  property_count: 1
  slug: cyolo-put-v1-search-domain-request
jsonld:
- class_count: 1
  name: Cyolo Context
  property_count: 1
  slug: cyolo-context
layout: provider
modified: '2026-11-30'
name: Cyolo
nav: Providers
network: true
overview: 'Cyolo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, OT, Zero Trust, and Connectivity.


  The Cyolo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cyolo''s developer surface includes documentation, changelog, authentication, support, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Cyolo API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: cyolo-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 31.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 32.3
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cyolo Authentication
  slug: cyolo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cyolo Domain Security
  slug: cyolo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cyolo Vulnerability Disclosure
  slug: cyolo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cyolo Trust Center
  slug: cyolo-trust-center
  summary_line: ISO 27001
slug: cyolo
tags:
- Company
- Security
- OT
- Zero Trust
- Connectivity
website: https://cyolo.io
---

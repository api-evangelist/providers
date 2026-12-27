---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - '{''url'': ''https://www.wandera.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.jamf.com/ — a different registrable domain (wandera.com -> jamf.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.wandera.com
  baseurl_source: declared
  description: Query the risk states of enrolled devices and override device risk classifications. JWT bearer auth (15-minute tokens) obtained from Application ID/Secret via HTTP Basic. Base host https://api.wandera
  name: Wandera RADAR Risk API
  slug: wandera-radar-risk-api
- baseURL: https://api.wandera.com
  baseurl_source: declared
  description: Obtain a bearer JWT from Application ID/Secret.
  name: Wandera Authentication API
  slug: wandera-authentication-api
artifact_total: 12
collections:
- collection_type: postman
  name: RADAR Risk API
  slug: postman-wandera-radar-risk-api
- collection_type: open
  name: Wandera RADAR Risk Authentication API
  slug: open-wandera-authentication-api
- collection_type: open
  name: Wandera RADAR Authentication Risk API
  slug: open-wandera-risk-api
common:
- group: other
  href: https://artifacts.apis.io/wandera/capabilities/wandera-capability-edges.yml
  title: Wandera Business Capability Map
  type: CapabilityMap
  url: capabilities/wandera-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/wandera/security/wandera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wandera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wandera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.jamf.com/jamf-security/docs/risk-api-2
- group: docs
  title: ''
  type: APIReference
  url: https://developer.jamf.com/jamf-security/docs/risk-api-2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jamf
- group: build
  title: ''
  type: Postman
  url: https://github.com/jamf/RADAR_API_Postman_Collection
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jamf.com/
- group: operate
  title: ''
  type: Support
  url: https://www.jamf.com/support/
- group: docs
  href: https://artifacts.apis.io/wandera/openapi/wandera-risk-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/wandera-risk-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/wandera/authentication/wandera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wandera-authentication.yml
- group: design
  href: https://artifacts.apis.io/wandera/errors/wandera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wandera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wandera/conventions/wandera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wandera-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wandera/rate-limits/wandera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wandera-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wandera/lifecycle/wandera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wandera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wandera/conformance/wandera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wandera-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.jamf.com/
- group: design
  href: https://artifacts.apis.io/wandera/data-model/wandera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wandera-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wandera/mcp/wandera-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wandera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wandera/llms/wandera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wandera-llms.txt
- group: other
  href: https://artifacts.apis.io/wandera/overlays/wandera-risk-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wandera-risk-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wandera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wandera/well-known/wandera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wandera-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wandera/well-known/wandera-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wandera-security.txt
- group: auth
  href: https://artifacts.apis.io/wandera/security/wandera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wandera-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.jamf.com/security/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/wandera/security/wandera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wandera-trust-center.yml
created: '2026-07-17'
description: Wandera was a zero-trust mobile security company (backed by Bessemer Venture Partners and Sapphire Ventures) that Jamf acquired in July 2021 for approximately $400M. Its technology is now sold as Jamf Security Cloud (RADAR), providing mobile threat defense, Zero Trust Network Access (ZTNA), and data policy for mobile and desktop fleets. Wandera exposes a REST Risk API on the api.wandera.com host — documented on the Jamf Developer portal — that lets security integrations query the risk state of enrolled devices and override device risk classifications, using a short-lived JWT obtained from an Application ID/Secret pair.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wandera.png
layout: provider
modified: '2026-07-21'
name: Wandera
nav: Providers
network: true
overview: 'Wandera is listed with 2 APIs on the [APIs.io](https://apis.io/) network: RADAR Risk API and Authentication API. Tagged areas include Company, Cybersecurity, Mobile Security, Zero Trust, and Mobile Threat Defense.


  The Wandera catalog on APIs.io includes 1 Spectral governance ruleset.


  Wandera''s developer surface includes documentation, API reference, support, authentication, and 23 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 2
  name: Wandera Rate Limits
  slug: wandera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Wandera API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: wandera-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 68.9
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wandera/wandera-2026-08-17T082834.png
security:
- kind: authentication
  name: Wandera Authentication
  slug: wandera-authentication
  summary_line: http-basic/http-bearer · 2 schemes
- kind: domain-security
  name: Wandera Domain Security
  slug: wandera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wandera Vulnerability Disclosure
  slug: wandera-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wandera Trust Center
  slug: wandera-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701, PCI DSS, HIPAA, GDPR, CCPA, CPRA, CSA STAR, Cyber Essentials, EU-US DPF, NIST 800-53 Rev. 5
skill_count: 1
skills:
- name: Query and override device risk (Wandera RADAR)
  slug: wandera-query-device-risk
  url: https://artifacts.apis.io/wandera/skills/wandera-query-device-risk.md
slug: wandera
tags:
- Company
- Cybersecurity
- Mobile Security
- Zero Trust
- Mobile Threat Defense
- Endpoint Security
- Device Risk
- Jamf
website: https://www.wandera.com/
---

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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dragos Agentic Access
  operation_count: 9
  slug: dragos-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: Customer-gated Dragos Platform SiteStore v2 API for tenants to read OT assets and alerts from their monitoring platform. Per-tenant host of the form https://<company>.platform.dragos.cloud. Authentica
  name: Dragos Platform SiteStore API
  slug: dragos-platform-sitestore-api
- baseURL: https://portal.dragos.com
  baseurl_source: declared
  description: The Indicators API from Dragos — 3 operation(s) for indicators.
  name: Dragos Indicators API
  slug: dragos-indicators-api
- baseURL: https://portal.dragos.com
  baseurl_source: declared
  description: The Products API from Dragos — 4 operation(s) for products.
  name: Dragos Products API
  slug: dragos-products-api
- baseURL: https://portal.dragos.com
  baseurl_source: declared
  description: The Tags API from Dragos — 2 operation(s) for tags.
  name: Dragos Tags API
  slug: dragos-tags-api
artifact_total: 13
collections:
- collection_type: open
  name: Dragos WorldView Indicators API
  slug: open-dragos-indicators-api
- collection_type: open
  name: Dragos WorldView Indicators Products API
  slug: open-dragos-products-api
- collection_type: open
  name: Dragos WorldView Indicators Tags API
  slug: open-dragos-tags-api
common:
- group: other
  href: https://artifacts.apis.io/dragos/capabilities/dragos-capability-edges.yml
  title: Dragos Business Capability Map
  type: CapabilityMap
  url: capabilities/dragos-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.dragos.com/
- group: auth
  href: https://artifacts.apis.io/dragos/security/dragos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dragos-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.dragos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dragos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://portal.dragos.com/api/v1/doc/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.dragos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dragos.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dragosinc
- group: operate
  title: ''
  type: Support
  url: https://www.dragos.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dragos.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dragos.com/privacy/
- group: docs
  href: https://artifacts.apis.io/dragos/openapi/_original/dragos-worldview-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/dragos-worldview-openapi-original.json
- group: other
  href: https://artifacts.apis.io/dragos/overlays/dragos-worldview-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dragos-worldview-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dragos/packages/dragos-packages.yml
  title: ''
  type: Packages
  url: packages/dragos-packages.yml
- group: build
  href: https://artifacts.apis.io/dragos/packages/dragos-packages.yml
  title: ''
  type: SDKs
  url: packages/dragos-packages.yml
- group: agent
  href: https://artifacts.apis.io/dragos/well-known/dragos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dragos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dragos/well-known/dragos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dragos-security.txt
- group: agent
  href: https://artifacts.apis.io/dragos/mcp/dragos-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dragos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dragos/llms/dragos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dragos-llms.txt
- group: design
  href: https://artifacts.apis.io/dragos/conformance/dragos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dragos-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dragos.com/security-program/
- group: design
  href: https://artifacts.apis.io/dragos/errors/dragos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dragos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dragos/lifecycle/dragos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dragos-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dragos/lifecycle/dragos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dragos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dragos/conventions/dragos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dragos-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dragos/changelog/dragos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dragos-changelog.yml
- group: design
  href: https://artifacts.apis.io/dragos/data-model/dragos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dragos-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dragos/authentication/dragos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dragos-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dragos/agentic-access/dragos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dragos-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/dragos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dragos/security/dragos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dragos-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dragos.com/reporting-security-issues-to-dragos/
- group: commercial
  href: https://artifacts.apis.io/dragos/terms/dragos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dragos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dragos/privacy/dragos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dragos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dragos/compliance/dragos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dragos-compliance.yml
- group: other
  href: https://artifacts.apis.io/dragos/eligibility/dragos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dragos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dragos/ai-preferences/dragos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dragos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dragos/data-license/dragos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dragos-data-license.yml
created: '2026-07-17'
description: Dragos is an industrial (OT/ICS) cybersecurity company whose platform delivers OT asset visibility, threat detection, vulnerability management, and investigation and response purpose-built for industrial control system environments, supporting 600+ ICS protocols. Its public developer surface is the WorldView threat-intelligence API, which exposes Dragos WorldView reports and indicators of compromise (IP, domain, hostname, filename, MD5/SHA1/SHA256) for OT/ICS threats, with STIX 2.0 and CSV exports and tag-based classification. The Dragos Platform additionally offers a customer-gated SiteStore v2 API for tenants to read assets and alerts from the OT monitoring platform. Dragos is ISO/IEC 27001:2022 certified and provides SOC 2 Type II reports under NDA.
image: https://www.dragos.com/wp-content/uploads/2021/06/dragos-logo.svg
layout: provider
modified: '2026-07-18'
name: Dragos
nav: Providers
network: true
overview: 'Dragos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Indicators API, Products API, Tags API, and 1 more. Tagged areas include Company, Cybersecurity, OT Security, ICS, and Threat Intelligence.


  The Dragos catalog on APIs.io includes 1 Spectral governance ruleset.


  Dragos'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 32 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Dragos API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: dragos-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 49.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 49.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dragos/dragos-2026-07-25T212343.png
security:
- kind: authentication
  name: Dragos Authentication
  slug: dragos-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Dragos Domain Security
  slug: dragos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dragos Vulnerability Disclosure
  slug: dragos-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Pull OT threat indicators from Dragos WorldView
  slug: dragos-worldview-indicators
  url: https://artifacts.apis.io/dragos/skills/dragos-worldview-indicators.md
slug: dragos
tags:
- Company
- Cybersecurity
- OT Security
- ICS
- Threat Intelligence
- Industrial Control Systems
- Indicators of Compromise
- STIX
- Vulnerability Management
- Security
website: https://www.dragos.com/
---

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
  band: agent-aware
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A Security API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: A Security API
  slug: a-security-api
artifact_total: 12
asyncapis:
- description: ''
  name: A Security Webhooks
  slug: a-security-webhooks
common:
- group: design
  href: https://artifacts.apis.io/a-security/rules/a-security-rules.yml
  title: ''
  type: Spectral
  url: rules/a-security-rules.yml
- group: design
  href: https://artifacts.apis.io/a-security/json-ld/a-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/a-security/vocabulary/a-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a-security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/a-security/asyncapi/a-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/a-security-webhooks.yml
- group: design
  href: https://artifacts.apis.io/a-security/data-model/a-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a-security-data-model.yml
- group: operate
  href: https://artifacts.apis.io/a-security/changelog/a-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/a-security-changelog.yml
- group: auth
  href: https://artifacts.apis.io/a-security/security/a-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/a-security-trust-center.yml
- group: design
  href: https://artifacts.apis.io/a-security/conformance/a-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/a-security/hosts/a-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/a-security/vendors/a-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a-security-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a.security/terms-of-use
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.comeet.com/reference/getting-started-comeet-customers
- group: docs
  title: ''
  type: Documentation
  url: https://developers.comeet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.comeet.com/favicon.ico?v=4473eef852f4
- group: company
  title: ''
  type: Blog
  url: https://a.security/blog
- group: auth
  href: https://artifacts.apis.io/a-security/security/a-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a.security/
- group: company
  title: ''
  type: About
  url: https://a.security/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a.security/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.a.security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.a.security/
- group: company
  title: ''
  type: Careers
  url: https://www.comeet.com/jobs/a_security/EA.007
- group: other
  href: https://artifacts.apis.io/a-security/privacy/a-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/a-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/a-security/compliance/a-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/a-security-compliance.yml
coverage:
  checked: '2026-12-12'
  detail: Provider's documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://a.security/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: A Security (Ⓐ) is an Israeli-founded cybersecurity company building an autonomous offensive security and remediation platform. The product continuously discovers real attack paths inside an organization, validates whether they can actually be exploited by following each path until it proves what is truly exploitable, and then helps close those gaps before adversaries chain vulnerabilities into a breach. Positioned for organizations where failure is not an option, A Security is designed to operate at machine speed to keep pace with AI-enabled attackers. The company emerged from stealth in June 2026 with $37M in funding led by Lightspeed Venture Partners and Cyberstarts, with participation from Cerca Partners and angel investors including Wiz CEO Assaf Rappaport and Cyera CEO Yotam Segev. It was founded by Yossi Torati (CEO), Omer Gull (CPO), and Yuval Itzchakov (CTO), veterans of Check Point, Hunters, Sygnia, and the IDF's Unit 8200. A Security maintains SOC 2 and ISO 27001 certifications.
image: https://cdn.prod.website-files.com/6a041e8facd157fb46ab9f3a/6a40d1000039484e58d435c3_webclip.png
json_schemas:
- name: GetAuditLogsResponse
  property_count: 10
  slug: a-security-get-audit-logs-response
- name: PostLeadsRequest
  property_count: 23
  slug: a-security-post-leads-request
- name: PostPositionsRequest
  property_count: 38
  slug: a-security-post-positions-request
- name: PostPositionsResponse
  property_count: 22
  slug: a-security-post-positions-response
- name: PostPositionsUidCloneRequest
  property_count: 39
  slug: a-security-post-positions-uid-clone-request
- name: PostPositionsUidCloneResponse
  property_count: 22
  slug: a-security-post-positions-uid-clone-response
jsonld:
- class_count: 9
  name: A Security Context
  property_count: 71
  slug: a-security-context
layout: provider
modified: '2026-10-06'
name: A Security
nav: Providers
network: true
overview: 'A Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Offensive Security, and Penetration Testing.


  The A Security catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  A Security''s developer surface includes changelog, getting-started guide, documentation, engineering blog, and 20 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: A Security API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: a-security-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 31.6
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
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a-security/a-security-2026-07-25T181315.png
security:
- kind: domain-security
  name: A Security Domain Security
  slug: a-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: A Security Trust Center
  slug: a-security-trust-center
  summary_line: SOC 2, ISO 27001
slug: a-security
tags:
- Company
- Security
- Cybersecurity
- Offensive Security
- Penetration Testing
- Attack Path Management
- Autonomous Remediation
- AI Security
- Vulnerability Management
website: https://a.security/
---

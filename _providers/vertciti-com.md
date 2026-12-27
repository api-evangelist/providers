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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: vertciti Agentic Access
  operation_count: 68
  slug: vertciti-com-agentic-access
  summary_line: 68 operations · 30 acting
api_count: 2
apis:
- description: Test vectors for the IETF WIMSE HTTP Message Signatures profile, made up of positive and negative decision vectors and observations, plus a public benchmark package with a validator and outcome scorer
  name: WIMSE HTTP Signature Test Vectors and Public Benchmark
  slug: wimse-http-signature-test-vectors
- description: Deterministic, offline verifier that checks WIMSE HTTP Signature profile material against the published test vectors. Public source code, not a hosted endpoint.
  name: Agent Authorization Verifier
  slug: agent-authorization-verifier
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · admin API from vertciti, for v2 · admin.
  name: vertciti v2 · admin API
  slug: vertciti-com-v2-admin-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · committee API from vertciti, for v2 · committee.
  name: vertciti v2 · committee API
  slug: vertciti-com-v2-committee-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · deals API from vertciti, for v2 · deals.
  name: vertciti v2 · deals API
  slug: vertciti-com-v2-deals-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · documents API from vertciti, for v2 · documents.
  name: vertciti v2 · documents API
  slug: vertciti-com-v2-documents-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · intake & exports API from vertciti, for v2 · intake & exports.
  name: vertciti v2 · intake & exports API
  slug: vertciti-com-v2-intake-exports-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · portfolio API from vertciti, for v2 · portfolio.
  name: vertciti v2 · portfolio API
  slug: vertciti-com-v2-portfolio-api
- baseURL: https://github.com/HUIIIM/wimse-http-signature-test-vectors
  baseurl_source: declared
  description: The v2 · underwriting API from vertciti, for v2 · underwriting.
  name: vertciti v2 · underwriting API
  slug: vertciti-com-v2-underwriting-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/vertciti-com/agentic-access/vertciti-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertciti-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vertciti-com/rate-limits/vertciti-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vertciti-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/rules/vertciti-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vertciti-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/json-ld/vertciti-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertciti-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertciti-com/vocabulary/vertciti-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertciti-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vertciti-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/data-model/vertciti-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertciti-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/vertciti-com/cli/vertciti-com-cli.yml
  title: ''
  type: CLI
  url: cli/vertciti-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/vertciti-com/changelog/vertciti-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vertciti-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/conventions/vertciti-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vertciti-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vertciti-com/authentication/vertciti-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertciti-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/lifecycle/vertciti-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vertciti-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/errors/vertciti-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vertciti-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vertciti-com/conformance/vertciti-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertciti-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vertciti-com/overlays/vertciti-com-dealdesk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vertciti-com-dealdesk-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vertciti-com/llms/vertciti-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertciti-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vertciti-com/well-known/vertciti-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertciti-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vertciti-com/well-known/vertciti-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertciti-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertciti-com/hosts/vertciti-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vertciti-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/vertciti-com/integrations/vertciti-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vertciti-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vertciti-com/vendors/vertciti-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vertciti-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/vertciti-com/packages/vertciti-com-packages.yml
  title: ''
  type: SDKs
  url: packages/vertciti-com-packages.yml
- group: build
  href: https://artifacts.apis.io/vertciti-com/packages/vertciti-com-packages.yml
  title: ''
  type: Packages
  url: packages/vertciti-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/vertciti-com/security/vertciti-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vertciti-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vertciti-com/security/vertciti-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertciti-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertciti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vertciti.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HUIIIM
- group: operate
  title: ''
  type: Support
  url: https://vertciti.com/contact/
- group: operate
  title: ''
  type: ChangeLog
  url: https://vertciti.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://vertciti.com/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://vertciti.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://vertciti.com/team/
- group: operate
  title: ''
  type: StatusPage
  url: https://vertciti.com/status/
- group: auth
  title: ''
  type: TrustCenter
  url: https://vertciti.com/trust/
- group: auth
  title: ''
  type: Security
  url: https://vertciti.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertciti.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertciti.com/privacy/
- group: other
  title: ''
  type: APIsJSON
  url: https://vertciti.com/apis.json
- group: other
  title: ''
  type: X-api-catalog
  url: https://vertciti.com/.well-known/api-catalog
- group: other
  title: ''
  type: X-agent-governance
  url: https://vertciti.com/en/agents/
created: '2026-12-24'
description: 'vertciti is the brand of VERTCITY LLC, a New Jersey limited liability company founded by Jiahui Miao. Alongside its N=1 personal AI infrastructure work, it publishes open artifacts for verifying agent authorization: test vectors and a public benchmark for the WIMSE HTTP Message Signatures profile, backed by an individual IETF Internet-Draft (draft-miao-wimse-http-signature-test-vectors), a deterministic offline verifier, an authorization failure-mode taxonomy and a run-report template. The artifacts are GitHub repositories and Zenodo deposits. The provider states that it offers no hosted API, MCP server, A2A agent or OAuth authorization server.'
image: https://vertciti.com/favicon-512.png
json_schemas:
- name: DealListItem
  property_count: 17
  slug: vertciti-com-deal-list-item
- name: DealOut
  property_count: 14
  slug: vertciti-com-deal-out
- name: EvidenceIn
  property_count: 11
  slug: vertciti-com-evidence-in
- name: InstitutionalOut
  property_count: 11
  slug: vertciti-com-institutional-out
- name: OverviewOut
  property_count: 11
  slug: vertciti-com-overview-out
- name: RedTeamOut
  property_count: 13
  slug: vertciti-com-red-team-out
jsonld:
- class_count: 120
  name: Vertciti Com Context
  property_count: 288
  slug: vertciti-com-context
layout: provider
modified: '2026-12-24'
name: vertciti
nav: Providers
network: true
overview: 'vertciti publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including v2 · admin API, v2 · committee API, v2 · deals API, and 6 more. Tagged areas include Company, Agent Authorization, WIMSE, HTTP Message Signatures, and Test Vectors.


  The vertciti catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  vertciti''s developer surface includes CLI, changelog, authentication, documentation, support, engineering blog, and 35 more developer resources.'
plans:
- name: vertciti Plans Pricing
  plan_count: 0
  slug: vertciti-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: vertciti Rate Limits
  slug: vertciti-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: vertciti API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 5
  slug: vertciti-com-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 68.7
    developer_ergonomics: 45.9
    discoverability: 87.5
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: vertciti Authentication
  slug: vertciti-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: vertciti Domain Security
  slug: vertciti-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: vertciti Vulnerability Disclosure
  slug: vertciti-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: committee-decision
  slug: vertciti-com-committee-decision
  url: https://artifacts.apis.io/vertciti-com/skills/vertciti-com-committee-decision.md
- name: underwrite-deal
  slug: vertciti-com-underwrite-deal
  url: https://artifacts.apis.io/vertciti-com/skills/vertciti-com-underwrite-deal.md
slug: vertciti-com
tags:
- Company
- Agent Authorization
- WIMSE
- HTTP Message Signatures
- Test Vectors
- Verification
- Open Source
website: https://vertciti.com/
---

---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: APIsec provides a security testing platform for APIs, offering continuous automated vulnerability scanning and reporting.
  name: APIsec Platform API
  slug: apisec-platform-api
- baseURL: https://cloud.apisecapps.com
  baseurl_source: declared
  description: APIsec API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: APIsec API
  slug: fxlabs-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/fxlabs/plans/fxlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxlabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxlabs/rules/fxlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/fxlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/fxlabs/json-ld/fxlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fxlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/fxlabs/vocabulary/fxlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fxlabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fxlabs/data-model/fxlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fxlabs-data-model.yml
- group: build
  href: https://artifacts.apis.io/fxlabs/cli/fxlabs-cli.yml
  title: ''
  type: CLI
  url: cli/fxlabs-cli.yml
- group: operate
  href: https://artifacts.apis.io/fxlabs/changelog/fxlabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fxlabs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fxlabs/authentication/fxlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxlabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/fxlabs/conformance/fxlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxlabs-conformance.yml
- group: other
  href: https://artifacts.apis.io/fxlabs/hosts/fxlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fxlabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/fxlabs/integrations/fxlabs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fxlabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fxlabs/vendors/fxlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fxlabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apisec.ai/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.apisec.ai/media/truvantis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apisecapps.com/docs/intro
- group: auth
  href: https://artifacts.apis.io/fxlabs/security/fxlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apisec.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.apisec.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apisec.ai
- group: docs
  title: ''
  type: APIReference
  url: https://apisec-inc.github.io/documentation/
- group: other
  title: ''
  type: Platform
  url: https://apisec.ai/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://apisec.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://apisec.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://apisec.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://cloud.apisecapps.com
- group: operate
  title: ''
  type: Support
  url: https://apisec.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apisec.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apisec-inc
- group: learn
  title: ''
  type: LearningHub
  url: https://apisecuniversity.com
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/EQcRw73NF2
- group: other
  title: ''
  type: Research
  url: https://labs.apisec.ai
- group: agent
  href: https://artifacts.apis.io/fxlabs/skills/_index.yml
  title: APIsec Agent Skills (OWASP API Top 10 for AI coding agents)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fxlabs/llms/fxlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxlabs-llms.txt
coverage:
  checked: '2026-12-19'
  detail: Documentation is provided as HTML pages without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.apisecapps.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: APIsec (listed as "Fxlabs" in Canaan Partners' portfolio directory, which resolves to apisec.ai) is an AI-powered API and application security platform that delivers continuous, automated security testing across the full API lifecycle. Rather than only flagging potential issues, APIsec combines threat modeling, attack-surface mapping, and AI-driven exploit validation to prove which vulnerabilities are actually exploitable at runtime — producing replayable evidence and remediation guidance. Its products span the APIsec Platform (continuous scanning and OWASP API Top 10 coverage), apisec Surface (open-source mapping of APIs, endpoints, and AI connections), and a large practitioner community through APIsec University (150,000+ practitioners) and Discord (15,000+ members). The company also publishes open-source security tooling and Agent Skills that embed OWASP API Security Top 10 intelligence directly into AI coding agents such as Cursor, Claude Code, and Copilot.
image: https://raw.githubusercontent.com/apisec-inc/apisec-skills/main/logo.png
json_schemas:
- name: PostServicesCollectorEventRequest
  property_count: 2
  slug: fxlabs-post-services-collector-event-request
- name: PostServicesCollectorEventResponse
  property_count: 2
  slug: fxlabs-post-services-collector-event-response
jsonld:
- class_count: 2
  name: Fxlabs Context
  property_count: 4
  slug: fxlabs-context
layout: provider
modified: '2026-07-19'
name: APIsec
nav: Providers
network: true
overview: 'APIsec is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Security, Application Security, AppSec, and DevSecOps.


  The APIsec catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APIsec''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: APIsec Plans Pricing
  plan_count: 4
  slug: fxlabs-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: APIsec API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: fxlabs-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 44.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 44.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fxlabs/fxlabs-2026-07-25T215350.png
security:
- kind: authentication
  name: APIsec Authentication
  slug: fxlabs-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: APIsec Domain Security
  slug: fxlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: api-security-review
  slug: fxlabs-api-security-review
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-api-security-review.md
- name: auth-rbac-scaffold
  slug: fxlabs-auth-rbac-scaffold
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-auth-rbac-scaffold.md
- name: bola-detector
  slug: fxlabs-bola-detector
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-bola-detector.md
- name: injection-checker
  slug: fxlabs-injection-checker
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-injection-checker.md
- name: openapi-hardener
  slug: fxlabs-openapi-hardener
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-openapi-hardener.md
- name: security-test-generator
  slug: fxlabs-security-test-generator
  url: https://artifacts.apis.io/fxlabs/skills/fxlabs-security-test-generator.md
slug: fxlabs
tags:
- Company
- API Security
- Application Security
- AppSec
- DevSecOps
- Vulnerability Testing
- OWASP
- Cybersecurity
- Artificial Intelligence
- Agent Skills
website: https://apisec.ai
---

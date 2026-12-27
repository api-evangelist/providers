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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kissflow low-code platform
  name: Kissflow API
  slug: kissflow-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/kissflow/changelog/kissflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kissflow-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kissflow.com/compliance/
- group: design
  href: https://artifacts.apis.io/kissflow/conformance/kissflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kissflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kissflow/llms/kissflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kissflow-llms.txt
- group: auth
  href: https://artifacts.apis.io/kissflow/well-known/kissflow-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kissflow-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kissflow/well-known/kissflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kissflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/kissflow/hosts/kissflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kissflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/kissflow/vendors/kissflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kissflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/kissflow/packages/kissflow-packages.yml
  title: ''
  type: SDKs
  url: packages/kissflow-packages.yml
- group: build
  href: https://artifacts.apis.io/kissflow/packages/kissflow-packages.yml
  title: ''
  type: Packages
  url: packages/kissflow-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kissflow.com/workflow/glossary/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kissflow.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.kissflow.com/en/
- group: auth
  title: ''
  type: Security
  url: https://kissflow.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kissflow.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://kissflow.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://community.kissflow.com/login
- group: other
  title: ''
  type: Leadership
  url: https://kissflow.com/project/team/how-to-delegate-tasks-effectively/
- group: start
  title: ''
  type: GettingStarted
  url: https://kissflow.com/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://kissflow.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://kissflow.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kissflow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kissflow
- group: auth
  href: https://artifacts.apis.io/kissflow/security/kissflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kissflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kissflow/security/kissflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kissflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kissflow/security/kissflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kissflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kissflow.com
- group: commercial
  href: https://artifacts.apis.io/kissflow/terms/kissflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kissflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kissflow/privacy/kissflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kissflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kissflow/compliance/kissflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kissflow-compliance.yml
- group: other
  href: https://artifacts.apis.io/kissflow/eligibility/kissflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kissflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kissflow/ai-preferences/kissflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kissflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kissflow/data-license/kissflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kissflow-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kissflow/app-builder-plugin
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://academy.kissflow.com/api/graphql
  - status: 403
    url: https://kissflow.com/mcp
  - status: 403
    url: https://careers.kissflow.com/mcp
  - status: 200
    url: https://kissflow.com
  reason: partner-login
  state: gated
created: '2026-10-13'
description: Kissflow provides a low-code platform that enables enterprises to build custom applications, automate workflows, and integrate with existing systems using AI-driven tools. The solution supports rapid digital transformation across industries such as finance, healthcare, manufacturing, and retail, offering features like governance, security compliance, and a marketplace of pre-built apps. It aims to empower citizen developers and IT leaders to create end‑to‑end processes without extensive coding.
image: https://kissflow.com/hubfs/OG%20Homepage.webp
layout: provider
modified: '2026-10-13'
name: Kissflow
nav: Providers
network: true
overview: 'Kissflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Low-Code, Workflow Automation, Enterprise Apps, Integration, and Digital Transformation.


  Kissflow''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, documentation, and 28 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 37.1
  provenance:
    conformance: first-party
    mcp: unknown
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
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kissflow/kissflow-2026-11-03T134431.png
security:
- kind: domain-security
  name: Kissflow Domain Security
  slug: kissflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kissflow Vulnerability Disclosure
  slug: kissflow-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Kissflow Trust Center
  slug: kissflow-trust-center
  summary_line: SOC 2, ISO 27001
slug: kissflow
tags:
- Low-Code
- Workflow Automation
- Enterprise Apps
- Integration
- Digital Transformation
- Company
website: https://kissflow.com
---

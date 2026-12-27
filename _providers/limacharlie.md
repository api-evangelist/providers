---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 2
  name: LimaCharlie Agentic Access
  operation_count: 331
  slug: limacharlie-agentic-access
  summary_line: 331 operations · 122 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of API Keys.
  name: LimaCharlie Api Keys API
  slug: limacharlie-api-keys-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Artifacts.
  name: LimaCharlie Artifacts API
  slug: limacharlie-artifacts-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Billing.
  name: LimaCharlie Billing API
  slug: limacharlie-billing-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the CNAPP cloud-security posture, findings, and security graph.
  name: LimaCharlie Cloud Security API
  slug: limacharlie-cloud-security-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: 'Operations related to email security: mailbox coverage, the message index, campaigns, sender profiles, remediation audit, and standalone message analysis.'
  name: LimaCharlie Email Security API
  slug: limacharlie-email-security-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the Error logs.
  name: LimaCharlie Errors API
  slug: limacharlie-errors-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the exporting of data.
  name: LimaCharlie Exports API
  slug: limacharlie-exports-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Extensions.
  name: LimaCharlie Extensions API
  slug: limacharlie-extensions-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: The Feedback API from LimaCharlie, for feedback.
  name: LimaCharlie Feedback API
  slug: limacharlie-feedback-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Misc. Operations.
  name: LimaCharlie General API
  slug: limacharlie-general-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Groups.
  name: LimaCharlie Groups API
  slug: limacharlie-groups-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the configuration hive.
  name: LimaCharlie Hive API
  slug: limacharlie-hive-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Installation Keys.
  name: LimaCharlie Installation Keys API
  slug: limacharlie-installation-keys-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Jobs.
  name: LimaCharlie Jobs API
  slug: limacharlie-jobs-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Models.
  name: LimaCharlie Model Request API
  slug: limacharlie-model-request-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of sensor versions deployed.
  name: LimaCharlie Modules API
  slug: limacharlie-modules-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Organizations.
  name: LimaCharlie Organizations API
  slug: limacharlie-organizations-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the forwarding of data.
  name: LimaCharlie Outputs API
  slug: limacharlie-outputs-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Partners (MSSP control objects).
  name: LimaCharlie Partners API
  slug: limacharlie-partners-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the management of Payloads.
  name: LimaCharlie Payload API
  slug: limacharlie-payload-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: 'What LimaCharlie costs: public, per-user and per-organization prices and estimates.'
  name: LimaCharlie Pricing API
  slug: limacharlie-pricing-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to subscription and updating of Resources.
  name: LimaCharlie Resources API
  slug: limacharlie-resources-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to data retention, visualization and searching.
  name: LimaCharlie Retention API
  slug: limacharlie-retention-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the Detection & Response rules.
  name: LimaCharlie Rules API
  slug: limacharlie-rules-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the interaction with Schemas.
  name: LimaCharlie Schema API
  slug: limacharlie-schema-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the interaction with Sensors.
  name: LimaCharlie Sensors API
  slug: limacharlie-sensors-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to interaction with LimaCharlie Services.
  name: LimaCharlie Service API
  slug: limacharlie-service-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to the tagging of sensors.
  name: LimaCharlie Tags API
  slug: limacharlie-tags-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to user and permissions management.
  name: LimaCharlie Users API
  slug: limacharlie-users-api
- baseURL: https://api.limacharlie.io/v1
  baseurl_source: declared
  description: Operations related to Universal Sensor Protocol adapters.
  name: LimaCharlie USP API
  slug: limacharlie-usp-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/limacharlie/agentic-access/limacharlie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limacharlie-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/limacharlie/rate-limits/limacharlie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/limacharlie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/limacharlie/plans/limacharlie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limacharlie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/rules/limacharlie-rules.yml
  title: ''
  type: Spectral
  url: rules/limacharlie-rules.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/vocabulary/limacharlie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/limacharlie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/limacharlie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/limacharlie/changelog/limacharlie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limacharlie-changelog.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/conventions/limacharlie-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/limacharlie-conventions.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/conventions/limacharlie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/limacharlie-conventions.yml
- group: auth
  href: https://artifacts.apis.io/limacharlie/security/limacharlie-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/limacharlie-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/errors/limacharlie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limacharlie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limacharlie/conformance/limacharlie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limacharlie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limacharlie/llms/limacharlie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limacharlie-llms.txt
- group: auth
  href: https://artifacts.apis.io/limacharlie/well-known/limacharlie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limacharlie-security.txt
- group: auth
  href: https://artifacts.apis.io/limacharlie/well-known/limacharlie-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limacharlie-app-security.txt
- group: agent
  href: https://artifacts.apis.io/limacharlie/well-known/limacharlie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limacharlie-well-known.yml
- group: other
  href: https://artifacts.apis.io/limacharlie/hosts/limacharlie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limacharlie-hosts.yml
- group: other
  href: https://artifacts.apis.io/limacharlie/vendors/limacharlie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limacharlie-vendors.yml
- group: build
  href: https://artifacts.apis.io/limacharlie/packages/limacharlie-packages.yml
  title: ''
  type: SDKs
  url: packages/limacharlie-packages.yml
- group: build
  href: https://artifacts.apis.io/limacharlie/packages/limacharlie-packages.yml
  title: ''
  type: Packages
  url: packages/limacharlie-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://limacharlie.io/press
- group: docs
  title: ''
  type: APIReference
  url: https://docs.limacharlie.io/9-ai-sessions/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.limacharlie.io/1-getting-started/
- group: auth
  href: https://artifacts.apis.io/limacharlie/authentication/limacharlie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limacharlie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/limacharlie/security/limacharlie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/limacharlie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/limacharlie/security/limacharlie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limacharlie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limacharlie/security/limacharlie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limacharlie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limacharlie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://limacharlie.io/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://limacharlie.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limacharlie.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limacharlie.io/terms
- group: company
  title: ''
  type: Blog
  url: https://limacharlie.io/blog
- group: operate
  title: ''
  type: Support
  url: https://limacharlie.io/contact
created: '2026-12-05'
description: LimaCharlie provides a security infrastructure platform that leverages AI to automate detection, response, and investigation for modern cyber threats. The platform offers capabilities for threat hunting, incident response, security operations automation, and integrates with existing security tools. It serves security engineers, detection engineers, MSSPs, and enterprises, delivering real‑time analytics, automated playbooks, and a unified data lake for comprehensive visibility across endpoints, cloud workloads, and email. LimaCharlie aims to reduce mean time to detection and response while simplifying security operations for organizations of all sizes.
image: https://limacharlie.io/og/DEFAULT.png
layout: provider
modified: '2026-12-05'
name: LimaCharlie
nav: Providers
network: true
overview: 'LimaCharlie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Api Keys API, Artifacts API, Billing API, and 27 more. Tagged areas include Security, Artificial Intelligence, Automation, Threat Detection, and Incident Response.


  The LimaCharlie catalog on APIs.io includes 1 Spectral governance ruleset.


  LimaCharlie''s developer surface includes changelog, API reference, getting-started guide, authentication, documentation, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: LimaCharlie Plans Pricing
  plan_count: 3
  slug: limacharlie-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: LimaCharlie Rate Limits
  slug: limacharlie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LimaCharlie API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 12
  slug: limacharlie-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/limacharlie/limacharlie-2026-12-08T224730.png
security:
- kind: authentication
  name: LimaCharlie Authentication
  slug: limacharlie-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LimaCharlie Domain Security
  slug: limacharlie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LimaCharlie Vulnerability Disclosure
  slug: limacharlie-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LimaCharlie Trust Center
  slug: limacharlie-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: limacharlie-billing-view-invoices
  slug: limacharlie-billing-view-invoices
  url: https://artifacts.apis.io/limacharlie/skills/limacharlie-billing-view-invoices.md
- name: limacharlie-configure-output
  slug: limacharlie-configure-output
  url: https://artifacts.apis.io/limacharlie/skills/limacharlie-configure-output.md
- name: limacharlie-create-organization
  slug: limacharlie-create-organization
  url: https://artifacts.apis.io/limacharlie/skills/limacharlie-create-organization.md
- name: limacharlie-manage-partner-admins
  slug: limacharlie-manage-partner-admins
  url: https://artifacts.apis.io/limacharlie/skills/limacharlie-manage-partner-admins.md
- name: limacharlie-service-request
  slug: limacharlie-service-request
  url: https://artifacts.apis.io/limacharlie/skills/limacharlie-service-request.md
slug: limacharlie
tags:
- Security
- Artificial Intelligence
- Automation
- Threat Detection
- Incident Response
website: https://limacharlie.io/
---

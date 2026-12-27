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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ingest user actions and objects into per-workflow namespaces and asynchronously receive AI agent decisions (labels, risk scores, enforcement actions) via signed webhooks.
  name: SafetyKit Data API
  slug: safetykit-data-api
artifact_total: 7
asyncapis:
- description: ''
  name: Safetykit Webhooks
  slug: safetykit-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/safetykit/security/safetykit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safetykit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/safetykit/security/safetykit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safetykit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safetykit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.safetykit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.safetykit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.safetykit.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.safetykit.com/using-data-api/copy-and-paste-quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:support@safetykit.com
- group: company
  title: ''
  type: Blog
  url: https://safetykit.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetSafetyKit
- group: start
  title: ''
  type: SignUp
  url: https://app.safetykit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.safetykit.com/msa_2024-03-25.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.safetykit.com/privacy.pdf
- group: auth
  href: https://artifacts.apis.io/safetykit/security/safetykit-trust-center.yml
  title: ''
  type: Compliance
  url: security/safetykit-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: http://www.safetykitstatus.com/
- group: design
  href: https://artifacts.apis.io/safetykit/lifecycle/safetykit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safetykit-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/safetykit/authentication/safetykit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safetykit-authentication.yml
- group: design
  href: https://artifacts.apis.io/safetykit/conventions/safetykit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safetykit-conventions.yml
- group: design
  href: https://artifacts.apis.io/safetykit/asyncapi/safetykit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/safetykit-webhooks.yml
- group: design
  href: https://artifacts.apis.io/safetykit/errors/safetykit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safetykit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safetykit/data-model/safetykit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safetykit-data-model.yml
- group: design
  href: https://artifacts.apis.io/safetykit/conformance/safetykit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safetykit-conformance.yml
- group: build
  href: https://artifacts.apis.io/safetykit/packages/safetykit-packages.yml
  title: ''
  type: Packages
  url: packages/safetykit-packages.yml
- group: build
  href: https://artifacts.apis.io/safetykit/packages/safetykit-packages.yml
  title: ''
  type: SDKs
  url: packages/safetykit-packages.yml
- group: agent
  href: https://artifacts.apis.io/safetykit/mcp/safetykit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/safetykit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safetykit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/safetykit/well-known/safetykit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safetykit-well-known.yml
- group: agent
  href: https://artifacts.apis.io/safetykit/llms/safetykit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safetykit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/safetykit/terms/safetykit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safetykit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safetykit/privacy/safetykit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safetykit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safetykit/eligibility/safetykit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safetykit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/safetykit/data-license/safetykit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/safetykit-data-license.yml
created: '2026-07-17'
description: SafetyKit is an AI trust, safety, and fraud-detection platform that lets marketplaces, fintechs, and social and creator platforms deploy AI agents to automate risk reviews, onboarding, and investigations. Its Data API ingests every user action and object through a lightweight SDK and API, organizes them into per-workflow namespaces, and asynchronously returns agent decisions — labels, risk scores, and enforcement actions such as account suspension — delivered back over signed webhooks. SafetyKit detects account takeover, multi-accounting, fake accounts, phishing, spam, harmful content, scams, and prohibited listings, and is used by companies including Upwork, Etsy, Eventbrite, Lyft, Discord, and Kickstarter.
image: https://cdn.prod.website-files.com/67f043481889440b9d0ed13e/67f043481889440b9d0ed170_a5826400373f60a9d521bc5bca8ad3f3_OG%20Image.jpg
layout: provider
modified: '2026-07-21'
name: SafetyKit
nav: Providers
network: true
overview: 'SafetyKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trust and Safety, Fraud Prevention, and Content Moderation.


  The SafetyKit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SafetyKit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 25 more developer resources.'
random_paper: 20
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 46.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 47.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/safetykit/safetykit-2026-08-17T081707.png
security:
- kind: authentication
  name: SafetyKit Authentication
  slug: safetykit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SafetyKit Domain Security
  slug: safetykit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SafetyKit Trust Center
  slug: safetykit-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: Verify and handle SafetyKit webhooks
  slug: safetykit-handle-webhooks
  url: https://artifacts.apis.io/safetykit/skills/safetykit-handle-webhooks.md
- name: Ingest an object and receive a risk decision
  slug: safetykit-ingest-and-decide
  url: https://artifacts.apis.io/safetykit/skills/safetykit-ingest-and-decide.md
slug: safetykit
tags:
- Company
- Artificial Intelligence
- Trust and Safety
- Fraud Prevention
- Content Moderation
- Risk Management
- AI Agents
- Compliance
website: https://www.safetykit.com
---

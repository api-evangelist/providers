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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Trusona Agentic Access
  operation_count: 15
  slug: trusona-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 2
apis:
- description: 'Legacy AAMVA identity-document proofing REST surface documented on the Trusona site rather than as an OpenAPI: barcode verifications, verifications, a verification lookup by transaction locator id, a '
  name: Trusona ID Proofing API (v2)
  slug: trusona-id-proofing-api-v2
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Devices API from Trusona — 1 operation(s) for devices.
  name: Trusona Devices API
  phrasing_intents:
  - id: getDevices
    intent: List devices used in a verification
    question: Which devices has a user used to complete a verification?
  phrasing_ops: 1
  slug: trusona-devices-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Documents API from Trusona — 2 operation(s) for documents.
  name: Trusona Documents API
  phrasing_intents:
  - id: getDocument
    intent: Get a verification's scanned document
    question: How do I download the scanned ID document from a verification?
  - id: getScannedImages
    intent: Get the scanned images of a verification document
    question: Where are the scanned image pages of a verification's document?
  phrasing_ops: 2
  slug: trusona-documents-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Encrypted Verifications API from Trusona — 3 operation(s) for encrypted verifications.
  name: Trusona Encrypted Verifications API
  phrasing_intents:
  - id: createEncryptedVerification
    intent: Create a verification with encrypted response
    question: How do I send a verification back to me encrypted with my own key?
  - id: getEncryptedVerification
    intent: Get an encrypted verification
    question: How do I decrypt the encrypted verification response?
  - id: getEncryptedDocument
    intent: Get the encrypted document of a verification
    question: Can I get the encrypted document of a verification?
  phrasing_ops: 3
  slug: trusona-encrypted-verifications-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The ID Verifications API from Trusona — 2 operation(s) for id verifications.
  name: Trusona ID Verifications API
  phrasing_intents:
  - id: createIdVerification
    intent: Verify a driver's license against DMV and MNO databases
    question: How do I start a driver license verification against DMV and MNO databases?
  - id: getIdVerification
    intent: Get driver license verification results
    question: Did the driver license verification I started come back?
  phrasing_ops: 2
  slug: trusona-id-verifications-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Messages API from Trusona — 2 operation(s) for messages.
  name: Trusona Messages API
  phrasing_intents:
  - id: getMessages
    intent: List messages sent in a verification
    question: What messages have been sent to the user during a verification?
  - id: createMessage
    intent: Send a message to a verification
    question: How do I send a message to a user during a verification?
  - id: getMessage
    intent: Get one message from a verification
    question: Can I fetch a single message from a verification?
  phrasing_ops: 3
  slug: trusona-messages-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Risk Scores API from Trusona — 1 operation(s) for risk scores.
  name: Trusona Risk Scores API
  phrasing_intents:
  - id: getRiskScores
    intent: Get risk scores for a verification
    question: What risk scores were assigned to a verification?
  phrasing_ops: 1
  slug: trusona-risk-scores-api
- baseURL: https://authcloud.trusona.net
  baseurl_source: declared
  description: The Verifications API from Trusona — 2 operation(s) for verifications.
  name: Trusona Verifications API
  phrasing_intents:
  - id: getVerifications
    intent: List verifications since a time or verification
    question: Which verifications were created or updated since a given date?
  - id: createVerification
    intent: Start a new verification
    question: How do I start a new verification with a callback URL?
  - id: getVerification
    intent: Get a verification by ID
    question: What is the status of a specific verification?
  phrasing_ops: 3
  slug: trusona-verifications-api
artifact_total: 18
asyncapis:
- description: ''
  name: Trusona Webhooks
  slug: trusona-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trusona/capabilities/trusona-capability-edges.yml
  title: Trusona Business Capability Map
  type: CapabilityMap
  url: capabilities/trusona-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/trusona/overlays/trusona-verification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trusona-verification-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/trusona/overlays/trusona-driver-license-verification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trusona-driver-license-verification-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trusona/agentic-access/trusona-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trusona-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trusona/security/trusona-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trusona-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trusona/security/trusona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusona-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trusona/authentication/trusona-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trusona-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.trusona.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trusona.com/integrations
- group: docs
  title: ''
  type: Documentation
  url: https://www.trusona.com/docs-and-guides
- group: docs
  title: ''
  type: APIReference
  url: https://authcloud.trusona.net/docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trusona.com/integrations/trusona-id-proofing-integration-guide
- group: operate
  title: ''
  type: Support
  url: https://help.trusona.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.trusona.com/category/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trusona.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trusona
- group: start
  title: ''
  type: Login
  url: https://dashboard.trusona.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trusona.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trusona.com/
- group: agent
  href: https://artifacts.apis.io/trusona/llms/trusona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trusona-llms.txt
- group: build
  href: https://artifacts.apis.io/trusona/packages/trusona-packages.yml
  title: ''
  type: Packages
  url: packages/trusona-packages.yml
- group: build
  href: https://artifacts.apis.io/trusona/packages/trusona-packages.yml
  title: ''
  type: SDKs
  url: packages/trusona-packages.yml
- group: agent
  href: https://artifacts.apis.io/trusona/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trusona/conventions/trusona-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trusona-conventions.yml
- group: design
  href: https://artifacts.apis.io/trusona/errors/trusona-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trusona-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trusona/lifecycle/trusona-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trusona-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trusona/conformance/trusona-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trusona-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trusona.com/
- group: design
  href: https://artifacts.apis.io/trusona/data-model/trusona-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trusona-data-model.yml
- group: design
  href: https://artifacts.apis.io/trusona/asyncapi/trusona-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trusona-webhooks.yml
- group: start
  href: https://artifacts.apis.io/trusona/sandbox/trusona-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trusona-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/trusona/plans/trusona-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trusona-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trusona/rate-limits/trusona-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trusona-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/trusona/privacy/trusona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trusona-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/trusona/atop-agent-skill
created: '2026-09-01'
description: Trusona is a Scottsdale, Arizona identity impersonation detection company founded in 2015 by fraud-prevention expert Ori Eisen, funded by Kleiner Perkins and advised by Frank Abagnale. Its ATO Protect suite verifies that the person behind a help-desk call, account-recovery request, MFA reset, HR onboarding or wire approval is really who they claim to be — checking a government-issued ID against authoritative sources such as State DMVs over the AAMVA network and layering SIM-swap/port-out detection, patented man-in-the-middle detection (US Patent 10,601,859) and anti-replay technology, deliberately without a liveness selfie. Trusona publishes two OpenAPI 3.1 contracts at authcloud.trusona.net — the Verification API (v2.2.0) and the Driver License Verification API (v1.0.0) — a legacy AAMVA ID Proofing v2 REST surface, an Apache-2.0 Claude Agent Skill, an llms.txt, and server/mobile SDKs for Java, Ruby, JavaScript, .NET, C, iOS and Android.
finops:
- has_sources: true
  method: derived
  name: Trusona Finops
  primary_unit: ''
  service_category: ''
  slug: trusona-finops
  template: true
image: https://www.trusona.com/wp-content/uploads/2020/12/Trusona_logomark.png
layout: provider
modified: '2026-09-01'
name: Trusona
nav: Providers
network: true
overview: 'Trusona publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Devices API, Documents API, Encrypted Verifications API, and 5 more. Tagged areas include Company, Authentication, Identity, Identity Verification, and Fraud Prevention.


  The Trusona catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Trusona''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, sandbox, and 28 more developer resources.'
plans:
- name: Trusona Plans Pricing
  plan_count: 0
  slug: trusona-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Trusona Rate Limits
  slug: trusona-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Trusona API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: trusona-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 17.9
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.43
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trusona/trusona-2026-09-02T164411.png
security:
- kind: authentication
  name: Trusona Authentication
  slug: trusona-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trusona Domain Security
  slug: trusona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trusona Trust Center
  slug: trusona-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: atop-api
  slug: trusona-atop-api
  url: https://artifacts.apis.io/trusona/skills/trusona-atop-api.md
slug: trusona
tags:
- Company
- Authentication
- Identity
- Identity Verification
- Fraud Prevention
- Account Takeover
- Security
- Deepfake Detection
- Cybersecurity
- Agent Skills
website: https://www.trusona.com/
---

---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Fasten Health Agentic Access
  operation_count: 12
  slug: fasten-health-agentic-access
  summary_line: 12 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Fasten OnPrem is an open-source, self-hosted, personal and family electronic medical record manager written in Go (47%) and TypeScript (35%). It runs as a Docker container behind HTTPS/TLS, supports m
  name: Fasten OnPrem
  slug: fasten-onprem
- description: Fasten Connect emits HMAC-verified webhook events to notify integrators of asynchronous operations such as EHI export completion, connection lifecycle changes, and TEFCA workflow updates. Documentatio
  name: Fasten Connect Webhooks
  slug: fasten-connect-webhooks
- description: Stitch is Fasten Connect's client-side embeddable component that lets a patient pick their healthcare provider, authenticate, and grant data-sharing consent inside a host application. Stitch is shippe
  name: Fasten Stitch Client SDKs
  slug: fasten-stitch
- description: Identity proofing endpoints and guides cover Fasten-issued identity verification as well as a Bring Your Own Identity path for integrators that already meet NIST IAL2 / TEFCA IAS requirements. Documen
  name: Fasten Identity Proofing & TEFCA IAS
  slug: fasten-identity-proofing
- description: Apache 2.0 licensed Go client library and generated FHIR resource models used by Fasten's services to parse, validate, and emit FHIR R4 payloads. Maintained as a standalone open source dependency.
  name: gofhir-models
  slug: gofhir-models
- description: MIT-licensed React component library for rendering FHIR resources, useful for building patient portals and clinical viewers on top of Fasten data.
  name: fhir-react
  slug: fhir-react
- description: Standalone FHIR-based developer tools derived from the main Fasten platform, including catalog browsing, display component previews, and other utilities for working with FHIR data.
  name: Fasten Toolbox
  slug: fasten-toolbox
- description: Apache 2.0 licensed modern PDF library for Go with a layout engine, HTML-to-PDF conversion, form-fill support, digital signatures, and barcode rendering. Open-sourced by Fasten to power patient-facing
  name: Folio
  slug: folio
- description: MIT-licensed JavaScript starter project that demonstrates an end-to-end Fasten Connect integration — credential setup, Stitch embed, bulk EHI export request, and webhook-driven download.
  name: Fasten Connect Quickstart Sample
  slug: fasten-connect-quickstart
- description: GPL-3.0 licensed Python proof-of-concept for AI-powered health insights — exploratory work on conversational querying of a patient's longitudinal medical record using LLMs.
  name: Fasten Answers AI
  slug: fasten-answers-ai
- baseURL: https://api.connect.fastenhealth.com/v1
  baseurl_source: declared
  description: Customer (organization) facing APIs
  name: Fasten Health Bridge API
  phrasing_intents:
  - id: getBridgeCatalog
    intent: Look up supported healthcare institutions
    question: Which healthcare institutions can I connect to through Fasten Connect?
  - id: getBridgeCatalogExport
    intent: Download the full Fasten Connect catalog
    question: Where can I get every brand, portal and endpoint Fasten Connect supports in one download?
  - id: postBridgeCatalogSearch
    intent: Search supported healthcare institutions
    question: How do I search supported institutions by name?
  - id: getBridgeOrg
    intent: Get information about my organization
    question: What information is stored about my organization in Fasten Connect?
  - id: getBridgeOrgConnectionByOrgConnectionId
    intent: Check an organization connection
    question: Is a patient's connection to their healthcare provider still active?
  - id: postBridgeVaultConnectionRevoke
    intent: Revoke TEFCA synthetic patient connections
    question: How do I clear a TEFCA synthetic test patient's connections?
  - id: getBridgeConnect
    intent: Start a patient portal connection
    question: How does a patient connect to their healthcare provider's portal?
  - id: getBridgeReconnect
    intent: Reconnect an existing patient authorization
    question: How do I reconnect a patient whose authorization expired?
  phrasing_ops: 12
  slug: fasten-health-bridge-api
artifact_total: 22
asyncapis:
- description: ''
  name: Fasten Health Webhooks
  slug: fasten-health-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fasten-health/capabilities/fasten-health-capability-edges.yml
  title: Fasten Health Business Capability Map
  type: CapabilityMap
  url: capabilities/fasten-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fasten-health/agentic-access/fasten-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fasten-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fasten-health/authentication/fasten-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fasten-health-authentication.yml
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/fastenhealth/fasten-onprem/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/fasten-health/security/fasten-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fasten-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fastenhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connect.fastenhealth.com
- group: build
  title: fasten-onprem (flagship repo)
  type: GitHub
  url: https://github.com/fastenhealth/fasten-onprem
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/fastenhealth
- group: company
  title: ''
  type: Blog
  url: https://blog.fastenhealth.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.connect.fastenhealth.com/changelog
- group: start
  title: Fasten Connect Developer Portal
  type: Signup
  url: https://portal.connect.fastenhealth.com
- group: commercial
  title: Contact Sales (Book a Demo)
  type: Pricing
  url: https://www.fastenhealth.com
- group: operate
  title: ''
  type: Support
  url: https://docs.connect.fastenhealth.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://docs.connect.fastenhealth.com/faqs
- group: commercial
  title: GPL-3.0 (Fasten OnPrem)
  type: License
  url: https://github.com/fastenhealth/fasten-onprem/blob/main/LICENSE.md
- group: other
  title: GHCR ghcr.io/fastenhealth/fasten-onprem
  type: ContainerImage
  url: https://github.com/fastenhealth/fasten-onprem/pkgs/container/fasten-onprem
- group: start
  title: ''
  type: Sandbox
  url: https://docs.connect.fastenhealth.com/guides/test-data
- group: build
  title: ''
  type: Examples
  url: https://github.com/fastenhealth/fasten-connect-quickstart
- group: start
  title: fooclinic Demo Medical Clinic
  type: Demo
  url: https://github.com/fastenhealth/fooclinic
- group: operate
  title: ''
  type: Status
  url: https://status.fastenhealth.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fastenhealth.com/
- group: company
  title: ''
  type: Careers
  url: https://wellfound.com/company/fasten-health
- group: start
  title: Fasten Connect Developer Portal
  type: DeveloperPortal
  url: https://portal.fastenhealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.connect.fastenhealth.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.fastenhealth.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://portal.fastenhealth.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fastenhealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.fastenhealth.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policy.fastenhealth.com/connect/privacy_policy.html
- group: other
  href: https://artifacts.apis.io/fasten-health/a2a/fasten-health-a2a.yml
  title: A2A agent card served at docs.connect.fastenhealth.com (graded near-conformant)
  type: AgentCard
  url: a2a/fasten-health-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fasten-health/skills/_index.yml
  title: Provider-published Agent Skill (saved verbatim)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fasten-health/llms/fasten-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fasten-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/fasten-health/well-known/fasten-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fasten-health-well-known.yml
- group: build
  href: https://artifacts.apis.io/fasten-health/packages/fasten-health-packages.yml
  title: ''
  type: Packages
  url: packages/fasten-health-packages.yml
- group: build
  href: https://artifacts.apis.io/fasten-health/packages/fasten-health-packages.yml
  title: Stitch client SDKs (npm) + Go libraries
  type: SDKs
  url: packages/fasten-health-packages.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/conventions/fasten-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fasten-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/conventions/fasten-health-conventions.yml
  title: Natural-key idempotency on org_connection_id (POST /bridge/fhir/ehi-export)
  type: Idempotency
  url: conventions/fasten-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/errors/fasten-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fasten-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/lifecycle/fasten-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fasten-health-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fasten-health/changelog/fasten-health-changelog.yml
  title: Structured changelog (72 dated entries, 2024-09-30..2026-08-04)
  type: ChangeLog
  url: changelog/fasten-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/conformance/fasten-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fasten-health-conformance.yml
- group: auth
  title: SOC 2 + HIPAA, CARIN Alliance Code of Conduct signatory
  type: Compliance
  url: https://trust.fastenhealth.com/
- group: auth
  href: https://artifacts.apis.io/fasten-health/security/fasten-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fasten-health-trust-center.yml
- group: start
  href: https://artifacts.apis.io/fasten-health/sandbox/fasten-health-sandbox.yml
  title: FooClinic sandbox, TEFCA C-CDA fixtures, test/live key modes
  type: Sandbox
  url: sandbox/fasten-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/data-model/fasten-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fasten-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/components/fasten-health-components.yml
  title: ''
  type: Components
  url: components/fasten-health-components.yml
- group: auth
  href: https://artifacts.apis.io/fasten-health/scopes/fasten-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fasten-health-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/fasten-health/plans/fasten-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fasten-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fasten-health/rate-limits/fasten-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fasten-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fasten-health/asyncapi/fasten-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fasten-health-webhooks.yml
- group: other
  href: https://artifacts.apis.io/fasten-health/overlays/fasten-health-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fasten-health-connect-overlay.yaml
- group: operate
  title: ''
  type: Contact
  url: mailto:support@fastenhealth.com
- group: commercial
  href: https://artifacts.apis.io/fasten-health/terms/fasten-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fasten-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fasten-health/privacy/fasten-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fasten-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fasten-health/compliance/fasten-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fasten-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/fasten-health/eligibility/fasten-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fasten-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fasten-health/data-license/fasten-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fasten-health-data-license.yml
created: '2026-05-25'
description: Fasten Health is a healthcare data interoperability company offering a unified medical record platform that gives patients and developers access to clinical data across the U.S. healthcare system. Fasten began as an open-source project — Fasten OnPrem, a self-hosted personal/family electronic medical record manager that ingests FHIR Bundles and is distributed under GPL-3.0 with 2.7k+ GitHub stars. The team then productized the connectivity layer as Fasten Connect, a commercial REST + FHIR API and Stitch client SDK suite that lets developers retrieve clinical records from 50,000+ healthcare systems and 60,000+ organizations including Epic, Cerner, MyChart, Kaiser Permanente, HCA, Ascension, Humana, and Medicare. Founded by engineers who lived through the fragmentation of health data firsthand and based in New York City, Fasten ships GPL/MIT/Apache 2.0 open source repos alongside the hosted Fasten Connect platform.
finops:
- has_sources: true
  method: derived
  name: Fasten Health Finops
  primary_unit: ''
  service_category: ''
  slug: fasten-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fasten-health.png
layout: provider
modified: '2026-08-14'
name: Fasten Health
nav: Providers
network: true
overview: 'Fasten Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bridge API, and 10 more. Tagged areas include Healthcare, FHIR, Personal Health Record, Electronic Medical Record, and Health Data Interoperability.


  The Fasten Health catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fasten Health''s developer surface includes authentication, documentation, GitHub presence, engineering blog, changelog, signup flow, pricing, and 51 more developer resources.'
plans:
- name: Fasten Health Plans Pricing
  plan_count: 1
  slug: fasten-health-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Fasten Health Rate Limits
  slug: fasten-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fasten Health API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: fasten-health-rules
scopes:
- name: Fasten Health Scopes
  scope_count: 5
  slug: fasten-health-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 12.1
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.2
  coverage:
    artifact_dirs: 43
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 76.7
    discoverability: 64.3
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fasten-health/fasten-health-2026-06-20T181048.png
security:
- kind: authentication
  name: Fasten Health Authentication
  slug: fasten-health-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Fasten Health Domain Security
  slug: fasten-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fasten Health Trust Center
  slug: fasten-health-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: Fastenhealth
  slug: fasten-health-fastenhealth-skill
  url: https://artifacts.apis.io/fasten-health/skills/fasten-health-fastenhealth-skill.md
slug: fasten-health
tags:
- Healthcare
- FHIR
- Personal Health Record
- Electronic Medical Record
- Health Data Interoperability
- TEFCA
- EHI Export
- Patient Consent
- Self-Hosted
- Open Source
- HL7
- Healthcare Connectivity
- A2A
website: https://www.fastenhealth.com
---

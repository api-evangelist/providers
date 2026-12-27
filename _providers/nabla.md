---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Nabla Agentic Access
  operation_count: 5
  slug: nabla-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- description: The Nabla Core API transcribes medical encounters, generates structured clinical notes (for example SOAP), extracts FHIR-normalized data with ICD-10 and LOINC coding, produces multilingual patient-fac
  name: Nabla Core API
  slug: nabla-core-api
- description: The Server API is intended for server-to-server interactions, allowing backend systems to manage Copilot users and resources via OAuth 2.0 client credentials. OAuth clients can be configured with a JW
  name: Nabla Copilot Server API
  slug: nabla-copilot-server-api
- description: The User API enables client-side applications to act on behalf of an individual user by exchanging server-issued access and refresh tokens to autonomously call the Nabla Core API. Includes WebSocket t
  name: Nabla Copilot User API
  slug: nabla-copilot-user-api
- baseURL: https://api.nabla.com
  baseurl_source: declared
  description: OAuth and JWT token endpoints.
  name: Nabla Authentication API
  slug: nabla-authentication-api
- baseURL: https://api.nabla.com
  baseurl_source: declared
  description: Medical-grade speech-to-text endpoints.
  name: Nabla Transcription API
  slug: nabla-transcription-api
artifact_total: 38
collections:
- collection_type: open
  name: Nabla Core Authentication API
  slug: open-nabla-authentication-api
- collection_type: open
  name: Nabla Core Authentication Transcription API
  slug: open-nabla-transcription-api
- collection_type: open
  name: Nabla Core API
  slug: open-nabla
common:
- group: commercial
  href: https://artifacts.apis.io/nabla/plans/nabla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nabla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nabla/rate-limits/nabla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nabla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nabla/finops/nabla-finops.yml
  title: ''
  type: FinOps
  url: finops/nabla-finops.yml
- group: other
  href: https://artifacts.apis.io/nabla/capabilities/nabla-capability-edges.yml
  title: Nabla Business Capability Map
  type: CapabilityMap
  url: capabilities/nabla-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nabla/agentic-access/nabla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nabla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nabla/security/nabla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nabla-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nabla/security/nabla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nabla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nabla/security/nabla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nabla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nabla/authentication/nabla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nabla-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.nabla.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nabla.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nabla.com/guides/intro
- group: auth
  title: ''
  type: Authentication
  url: https://docs.nabla.com/guides/authentication
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.nabla.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nabla.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nabla.com/blog
- group: company
  title: ''
  type: Newsletter
  url: https://thehealthcarehoagie.substack.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.nabla.com/contact
- group: other
  title: ''
  type: Email
  url: mailto:contact@nabla.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nabla
- group: build
  title: ''
  type: SampleApp
  url: https://github.com/nabla/sample-app
- group: build
  title: ''
  type: CopilotSampleApp
  url: https://github.com/nabla/copilot-sample
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nabla-technologies
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nabla_tech
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Adoption
  url: ''
- group: other
  title: ''
  type: Offices
  url: ''
- group: other
  href: https://artifacts.apis.io/nabla/compliance/nabla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nabla-compliance.yml
created: '2026-05-23'
description: Nabla provides ambient AI for clinicians through its Copilot product, which generates clinical notes from patient encounters across more than 85,000 clinicians and 150+ health organizations. Nabla also publishes a public Core API that exposes the same underlying capabilities (medical transcription, structured note generation, FHIR-normalized data extraction, multilingual patient summaries, magic edit, custom dictionary, dot phrases, and dictation) to third-party telehealth platforms, EHRs, and voice-enabled applications. Authentication uses OAuth 2.0 client credentials for the Server API and JWT-based access tokens for the User API.
features:
- description: Automatic generation of clinical notes from patient encounters.
  name: Ambient AI Documentation
- description: Medical-grade speech-to-text via real-time WebSocket, REST, and async endpoints for audio files up to 60 minutes.
  name: Medical Transcription
- description: Transforms transcripts into structured clinical notes (for example SOAP) with customization options.
  name: Note Generation
- description: Refine generated notes using natural-language instructions for last-mile customization.
  name: Magic Edit
- description: Patient-friendly post-visit instructions with multilingual support.
  name: Patient Summaries
- description: Extraction of FHIR-compatible structured data with ICD-10 and LOINC coding.
  name: FHIR Data Extraction
- description: Real-time transcription of dictated clinician speech.
  name: Medical Dictation
- description: Auto-detection of provider-defined macros that expand into structured note sections.
  name: Dot Phrases
- description: Specialized terminology for improved accuracy in niche domains.
  name: Custom Dictionary
- description: Structured feedback APIs for measuring and improving generated content.
  name: Feedback Reporting
- description: Copilot app available as web app, iOS, Android, and Chrome extension.
  name: Multi-Platform Copilot
finops:
- has_sources: false
  method: generated
  name: Nabla Finops
  primary_unit: ''
  service_category: API
  slug: nabla-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nabla.png
integrations:
- description: EHR integration partner.
  name: Epic
- description: EHR integration partner.
  name: athenahealth
- description: EHR integration partner.
  name: Oracle Health
- description: EHR integration partner.
  name: NextGen
- description: EHR integration partner.
  name: Arya
- description: EHR integration partner.
  name: Greenway
layout: provider
modified: '2026-05-23'
name: Nabla
nav: Providers
network: true
overview: 'Nabla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Transcription API, and 3 more. Tagged areas include Healthcare, Ambient AI, Clinical Documentation, Medical Transcription, and Speech Recognition.


  The Nabla catalog on APIs.io includes 1 Spectral governance ruleset.


  Nabla''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 21 more developer resources.'
plans:
- name: Nabla Plans Pricing
  plan_count: 1
  slug: nabla-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Nabla Rate Limits
  slug: nabla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Nabla API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 1
  slug: nabla-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nabla/nabla-2026-06-20T185922.png
security:
- kind: authentication
  name: Nabla Authentication
  slug: nabla-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nabla Domain Security
  slug: nabla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nabla Vulnerability Disclosure
  slug: nabla-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nabla Trust Center
  slug: nabla-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: nabla
tags:
- Healthcare
- Ambient AI
- Clinical Documentation
- Medical Transcription
- Speech Recognition
- FHIR
- SOAP Notes
- Voice
- EHR Integration
use_cases:
- description: Ambient note generation for outpatient visits.
  name: Outpatient Documentation
- description: Integrated documentation for telehealth providers.
  name: Telehealth Documentation
- description: Sync notes and structured data into major EHRs.
  name: EHR Integration
- description: Foundation for third-party voice-enabled clinical tools.
  name: Voice-Enabled Applications
website: https://www.nabla.com/
---

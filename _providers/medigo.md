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
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Medigo Agentic Access
  operation_count: 25
  slug: medigo-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: File that contains content relevant to a medical inquiry
  name: Medigo Attachments API
  slug: medigo-attachments-api
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: The inquiries API from Medigo — 1 operation(s) for inquiries.
  name: Medigo Inquiries API
  slug: medigo-inquiries-api
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: Search endpoints
  name: Medigo Search API
  slug: medigo-search-api
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: Professional review of a diagnosis or treatment already suggested by a doctor
  name: Medigo Second Opinions API
  slug: medigo-second-opinions-api
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: Insurance TPA service APIs
  name: Medigo Tpa API
  slug: medigo-tpa-api
- baseURL: https://api.medigo.com/v2
  baseurl_source: declared
  description: Push notification related to events in MEDIGO's system
  name: Medigo Webhooks API
  slug: medigo-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Medigo Webhooks
  slug: medigo-webhooks
collections:
- collection_type: open
  name: MEDIGO attachments API
  slug: open-medigo-attachments-api
- collection_type: open
  name: MEDIGO attachments inquiries API
  slug: open-medigo-inquiries-api
- collection_type: open
  name: MEDIGO attachments search API
  slug: open-medigo-search-api
- collection_type: open
  name: MEDIGO attachments second-opinions API
  slug: open-medigo-second-opinions-api
- collection_type: open
  name: MEDIGO attachments tpa API
  slug: open-medigo-tpa-api
- collection_type: open
  name: MEDIGO attachments webhooks API
  slug: open-medigo-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/medigo/capabilities/medigo-capability-edges.yml
  title: Medigo Business Capability Map
  type: CapabilityMap
  url: capabilities/medigo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/medigo/overlays/medigo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medigo-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/medigo/agentic-access/medigo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medigo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/medigo/conventions/medigo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medigo-conventions.yml
- group: design
  href: https://artifacts.apis.io/medigo/errors/medigo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medigo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medigo/lifecycle/medigo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medigo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medigo/data-model/medigo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medigo-data-model.yml
- group: design
  href: https://artifacts.apis.io/medigo/asyncapi/medigo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/medigo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/medigo/mcp/medigo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/medigo-mcp.yml
- group: design
  href: https://artifacts.apis.io/medigo/conformance/medigo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medigo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medigo/llms/medigo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medigo-llms.txt
- group: agent
  href: https://artifacts.apis.io/medigo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/medigo/security/medigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medigo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medigo/authentication/medigo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medigo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.medigo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MEDIGO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medigo.com/partnership-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medigo.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.medigo.com/contact/
- group: commercial
  href: https://artifacts.apis.io/medigo/terms/medigo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medigo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medigo/privacy/medigo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medigo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medigo/eligibility/medigo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medigo-eligibility.yml
created: '2026-07-17'
description: Medigo (MEDIGO GmbH) is a Berlin-based health-tech company, founded in 2013, that enables global access to quality healthcare as a third party administrator (TPA). It helps insurers and organisations navigate healthcare worldwide with a curated provider network spanning 100+ countries, tech-driven cost containment, claims handling, medical concierge, and second medical opinions. Medigo exposes a partner REST API (MEDIGO API V2) that lets insurers and integrators manage members, insurance policies, terms and insured members, submit and track TPA claims, request and track second medical opinions, upload medical attachments, search procedures, and receive event webhooks. Backed by Accel and Atlantic Labs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medigo.png
layout: provider
modified: '2026-07-20'
name: Medigo
nav: Providers
network: true
overview: 'Medigo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Attachments API, Inquiries API, Search API, and 3 more. Tagged areas include Company, Consumer, Healthcare, Insurance, and Third-Party Administrator.


  The Medigo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Medigo''s developer surface includes authentication, support, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Medigo API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: medigo-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 36.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 52.3
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/medigo/medigo-2026-08-07T172347.png
security:
- kind: authentication
  name: Medigo Authentication
  slug: medigo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Medigo Domain Security
  slug: medigo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Onboard a TPA member under an insurance policy
  slug: medigo-onboard-tpa-member
  url: https://artifacts.apis.io/medigo/skills/medigo-onboard-tpa-member.md
- name: Request and track a MEDIGO second opinion
  slug: medigo-request-second-opinion
  url: https://artifacts.apis.io/medigo/skills/medigo-request-second-opinion.md
- name: Submit and track a TPA claim
  slug: medigo-submit-and-track-claim
  url: https://artifacts.apis.io/medigo/skills/medigo-submit-and-track-claim.md
slug: medigo
tags:
- Company
- Consumer
- Healthcare
- Insurance
- Third-Party Administrator
- Claims
- Cost Containment
- Second Medical Opinion
- Medical Travel
- Health Insurance
website: https://www.medigo.com
---

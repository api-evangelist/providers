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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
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
    mcp_server: documented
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://genhealth.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.genhealth.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genhealth.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.genhealth.ai/docs/prior-authorization-automation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genhealth.ai/docs/getting-started-1
- group: operate
  title: ''
  type: Support
  url: mailto:support@genhealth.ai
- group: company
  title: ''
  type: Blog
  url: https://genhealth.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genhealth
- group: start
  title: ''
  type: SignUp
  url: https://umpa.genhealth.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genhealth.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genhealth.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.genhealth.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.genhealth.ai
- group: auth
  title: ''
  type: Compliance
  url: https://trust.genhealth.ai
- group: agent
  href: https://artifacts.apis.io/genhealthai/llms/genhealthai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genhealthai-llms.txt
- group: agent
  href: https://artifacts.apis.io/genhealthai/mcp/genhealthai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genhealthai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/genhealthai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/genhealthai/authentication/genhealthai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genhealthai-authentication.yml
- group: design
  href: https://artifacts.apis.io/genhealthai/conformance/genhealthai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genhealthai-conformance.yml
- group: start
  href: https://artifacts.apis.io/genhealthai/sandbox/genhealthai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/genhealthai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/genhealthai/lifecycle/genhealthai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genhealthai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/genhealthai/changelog/genhealthai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/genhealthai-changelog.yml
- group: design
  href: https://artifacts.apis.io/genhealthai/conventions/genhealthai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genhealthai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/genhealthai/security/genhealthai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genhealthai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/genhealthai/terms/genhealthai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genhealthai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genhealthai/privacy/genhealthai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genhealthai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genhealthai/compliance/genhealthai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/genhealthai-compliance.yml
- group: other
  href: https://artifacts.apis.io/genhealthai/eligibility/genhealthai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genhealthai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genhealthai/ai-preferences/genhealthai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genhealthai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genhealthai/data-license/genhealthai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genhealthai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/genhealth/claude-code-healthcare-skills
created: '2026-07-17'
description: 'GenHealth.ai builds generative AI for healthcare operations, powered by a Large Medical Model (LMM) trained on sequences of medical events. Its products automate the administrative back office for providers, health plans, and DME suppliers: fax intake routing, prior authorization and medical-necessity review (UMPA), and revenue cycle management. The developer platform exposes an Inference API that generates simulated patient futures from demographic, ICD diagnosis, CPT/HCPCS procedure, and NDC medication codes, an Embeddings API for semantic search over medical sequences, and a UM/PA API that uploads, extracts, and adjudicates prior-authorization PDFs. GenHealth integrates with any FHIR server implementing the HL7 Da Vinci prior-authorization guides (CRD, DTR, PAS). The platform is SOC 2 and HIPAA compliant with a public trust center and status page.'
image: https://genhealth.ai/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.genhealth.ai over HTTP; 5 tools listed.
  name: GenHealth.ai MCP Server
  slug: genhealth-docs
modified: '2026-07-19'
name: GenHealth.ai
nav: Providers
network: true
overview: 'GenHealth.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Artificial Intelligence, and Generative AI.


  GenHealth.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 24 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 12.1
      score: 21.5
      weight: 0.15
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 55.0
    operational_transparency: 31.0
  previous_composite: 33.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genhealthai/genhealthai-2026-07-25T215613.png
security:
- kind: authentication
  name: GenHealth.ai Authentication
  slug: genhealthai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GenHealth.ai Domain Security
  slug: genhealthai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GenHealth.ai Trust Center
  slug: genhealthai-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: draft-response
  slug: genhealthai-draft-response
  url: https://artifacts.apis.io/genhealthai/skills/genhealthai-draft-response.md
- name: fax-intake-routing
  slug: genhealthai-fax-intake-routing
  url: https://artifacts.apis.io/genhealthai/skills/genhealthai-fax-intake-routing.md
- name: prior-auth-drafting
  slug: genhealthai-prior-auth-drafting
  url: https://artifacts.apis.io/genhealthai/skills/genhealthai-prior-auth-drafting.md
slug: genhealthai
tags:
- Company
- Health
- Healthcare
- Artificial Intelligence
- Generative AI
- Prior Authorization
- Revenue Cycle Management
- FHIR
- HL7 Da Vinci
- Medical Coding
- Utilization Management
website: https://genhealth.ai
---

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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: HealthSherpa Agentic Access
  operation_count: 17
  slug: healthsherpa-agentic-access
  summary_line: 17 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Enrollment Sessions API from HealthSherpa — 1 operation(s) for enrollment sessions.
  name: HealthSherpa Enrollment Sessions API
  slug: healthsherpa-enrollment-sessions-api
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Enrollments API from HealthSherpa — 7 operation(s) for enrollments.
  name: HealthSherpa Enrollments API
  slug: healthsherpa-enrollments-api
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Quotes API from HealthSherpa — 1 operation(s) for quotes.
  name: HealthSherpa Quotes API
  slug: healthsherpa-quotes-api
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Reference API from HealthSherpa — 3 operation(s) for reference.
  name: HealthSherpa Reference API
  slug: healthsherpa-reference-api
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Utility API from HealthSherpa — 1 operation(s) for utility.
  name: HealthSherpa Utility API
  slug: healthsherpa-utility-api
- baseURL: https://api.one.healthsherpa.com
  baseurl_source: declared
  description: The Policy Status API from HealthSherpa — 2 operation(s) for policy status.
  name: HealthSherpa Policy Status API
  slug: healthsherpa-policy-status-api
artifact_total: 17
asyncapis:
- description: ''
  name: Healthsherpa Ichra Webhooks
  slug: healthsherpa-ichra-webhooks
collections:
- collection_type: open
  name: HealthSherpa Public Enrollment Sessions API
  slug: open-healthsherpa-enrollment-sessions-api
- collection_type: open
  name: HealthSherpa Public Enrollment Sessions Enrollments API
  slug: open-healthsherpa-enrollments-api
- collection_type: open
  name: HealthSherpa Public Enrollment Sessions Quotes API
  slug: open-healthsherpa-quotes-api
- collection_type: open
  name: HealthSherpa Public Enrollment Sessions Reference API
  slug: open-healthsherpa-reference-api
- collection_type: open
  name: HealthSherpa Public Enrollment Sessions Utility API
  slug: open-healthsherpa-utility-api
common:
- group: other
  href: https://artifacts.apis.io/healthsherpa/capabilities/healthsherpa-capability-edges.yml
  title: HealthSherpa Business Capability Map
  type: CapabilityMap
  url: capabilities/healthsherpa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/healthsherpa/compliance/healthsherpa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthsherpa-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/healthsherpa/healthsherpa-ai-skills
- group: start
  title: ''
  type: DeveloperPortal
  url: https://one.healthsherpa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://one.healthsherpa.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://one.healthsherpa.com/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://one.healthsherpa.com/vibe-coders.html
- group: start
  title: ''
  type: SignUp
  url: https://one.healthsherpa.com/register.html
- group: start
  title: ''
  type: Login
  url: https://one.healthsherpa.com/portal.html
- group: operate
  title: ''
  type: Support
  url: mailto:developers@one.healthsherpa.com
- group: company
  title: ''
  type: Website
  url: https://www.healthsherpa.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthsherpa
- group: agent
  href: https://artifacts.apis.io/healthsherpa/llms/healthsherpa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthsherpa-llms.txt
- group: auth
  href: https://artifacts.apis.io/healthsherpa/authentication/healthsherpa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/healthsherpa-authentication.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/conventions/healthsherpa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/healthsherpa-conventions.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/conventions/healthsherpa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/healthsherpa-conventions.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/errors/healthsherpa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/healthsherpa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/lifecycle/healthsherpa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthsherpa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/data-model/healthsherpa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthsherpa-data-model.yml
- group: design
  href: https://artifacts.apis.io/healthsherpa/conformance/healthsherpa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthsherpa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.healthsherpa.com/agents_agencies
- group: agent
  href: https://artifacts.apis.io/healthsherpa/mcp/healthsherpa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/healthsherpa-mcp.yml
- group: other
  href: https://artifacts.apis.io/healthsherpa/overlays/healthsherpa-one-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/healthsherpa-one-overlay.yaml
- group: design
  href: https://artifacts.apis.io/healthsherpa/asyncapi/healthsherpa-ichra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/healthsherpa-ichra-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/healthsherpa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/healthsherpa/security/healthsherpa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthsherpa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/healthsherpa/agentic-access/healthsherpa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/healthsherpa-agentic-access.yml
created: '2026-07-17'
description: HealthSherpa is the leading ACA (Affordable Care Act) health insurance quoting and enrollment platform, and was the first company to partner with CMS to offer Enhanced Direct Enrollment (EDE) for agents. Its developer surface, HealthSherpa ONE (one.healthsherpa.com), exposes a public OpenAPI 3.1 REST API for on- and off-exchange ACA plan quoting, county/issuer/provider reference lookups, agent and self-service enrollment sessions, and an approval-gated direct enrollment API covering the full off-exchange (ICHRA) application lifecycle — create, update, submit, cancel, terminate, supporting-document upload, and payment redirect. Authentication is a single x-api-key header; enrollment writes support Idempotency-Key with 24-hour retention. Separate ICHRA and Medicare Partner APIs provide QuoteConnect/EnrollConnect, deeplinked enrollment, and webhooks. HealthSherpa publishes first-party Agent Skills, an llms.txt, and vibe-coding prompts for agents.
image: https://healthsherpa-21715791.hs-sites.com/hubfs/raw_assets/public/HealthSherpa%20Theme/HealthSherpa/images/favicon/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: HealthSherpa
nav: Providers
network: true
overview: 'HealthSherpa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Enrollment Sessions API, Enrollments API, Quotes API, and 3 more. Tagged areas include Company, Health Insurance, Healthcare, ACA, and Enrollment.


  The HealthSherpa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HealthSherpa''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, and 21 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: HealthSherpa API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 9
  slug: healthsherpa-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 16.6
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.4
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/healthsherpa/healthsherpa-2026-07-25T220840.png
security:
- kind: authentication
  name: HealthSherpa Authentication
  slug: healthsherpa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HealthSherpa Domain Security
  slug: healthsherpa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ichra-platform-integration
  slug: ichra-platform-integration
slug: healthsherpa
tags:
- Company
- Health Insurance
- Healthcare
- ACA
- Enrollment
- Quoting
- Insurance
- Enhanced Direct Enrollment
- ICHRA
website: https://www.healthsherpa.com
---

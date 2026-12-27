---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 30.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://analytics-service.neurable.com
  baseurl_source: declared
  description: The Core API from Neurable — 2 operation(s) for core.
  name: Neurable Core API
  slug: neurable-core-api
- baseURL: https://analytics-service.neurable.com
  baseurl_source: declared
  description: The OIDC API from Neurable — 2 operation(s) for oidc.
  name: Neurable OIDC API
  slug: neurable-oidc-api
- baseURL: https://analytics-service.neurable.com
  baseurl_source: declared
  description: The open API from Neurable — 1 operation(s) for open.
  name: Neurable Open API
  slug: neurable-open-api
- baseURL: https://analytics-service.neurable.com
  baseurl_source: declared
  description: The protected API from Neurable — 5 operation(s) for protected.
  name: Neurable Protected API
  slug: neurable-protected-api
- baseURL: https://analytics-service.neurable.com
  baseurl_source: declared
  description: The OAuth API from Neurable — 3 operation(s) for oauth.
  name: Neurable O Auth API
  slug: neurable-oauth-api
artifact_total: 21
collections:
- collection_type: open
  name: Analytics Service
  slug: open-neurable-analytics-service
- collection_type: open
  name: Brain Health Service
  slug: open-neurable-brain-health-service
- collection_type: open
  name: neu-pipe-service Core API
  slug: open-neurable-core-api
- collection_type: open
  name: neu-pipe-service O Auth API
  slug: open-neurable-oauth-api
- collection_type: open
  name: neu-pipe-service OIDC API
  slug: open-neurable-oidc-api
- collection_type: open
  name: Analytics Service Open API
  slug: open-neurable-open-api
- collection_type: open
  name: neu-pipe-service
  slug: open-neurable-pipe-service
- collection_type: open
  name: Analytics Service Protected API
  slug: open-neurable-protected-api
common:
- group: agent
  href: https://artifacts.apis.io/neurable/mcp/neurable-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/neurable-mcp.yml
- group: other
  href: https://artifacts.apis.io/neurable/overlays/neurable-analytics-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neurable-analytics-service-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/neurable/security/neurable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neurable.com/
- group: company
  title: ''
  type: About
  url: https://www.neurable.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.neurable.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.neurable.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.neurable.com/faqs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neurable
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neurable.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurable.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/neurable/authentication/neurable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neurable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/neurable/scopes/neurable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/neurable-scopes.yml
- group: design
  href: https://artifacts.apis.io/neurable/conventions/neurable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neurable-conventions.yml
- group: design
  href: https://artifacts.apis.io/neurable/lifecycle/neurable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neurable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neurable/conformance/neurable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neurable-conformance.yml
- group: design
  href: https://artifacts.apis.io/neurable/errors/neurable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neurable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neurable/data-model/neurable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neurable-data-model.yml
- group: agent
  href: https://artifacts.apis.io/neurable/well-known/neurable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neurable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/neurable/llms/neurable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neurable-llms.txt
- group: agent
  href: https://artifacts.apis.io/neurable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/neurable/terms/neurable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neurable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neurable/privacy/neurable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neurable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neurable/eligibility/neurable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neurable-eligibility.yml
created: '2026-08-04'
description: 'Neurable is a Boston, Massachusetts neurotechnology company, founded in 2015 on University of Michigan EEG signal-processing research, that builds non-invasive brain-computer interface (BCI) hardware and the AI models that interpret the signal. Its consumer product is the MW75 Neuro — Master & Dynamic over-ear headphones with dry conductive-fabric EEG electrodes that measure focus, fatigue and cognitive load — and it also ships an MW75 Neuro Research Kit (12-channel, 500 Hz raw EEG plus accelerometer/gyroscope, exported for LSL and BrainVision toolchains) and a partner Development Kit for hardware and software OEMs embedding Neurable sensing into their own devices. Neurable publishes no public developer portal or API reference, but its production backend services expose FastAPI-generated OpenAPI 3.1.0 descriptions at their host roots: an Analytics Service handling the EEG recording lifecycle and headset feature licensing, a real-time data processing pipe service that is also
  a full OpenID Connect authorization server, and a Brain Health Service.'
image: https://cdn.prod.website-files.com/65773cb2354a620eb230d1e4/657b30529e7a3d9845248e54_Neurable-December-Opengraph%20(2).jpg
layout: provider
modified: '2026-08-04'
name: Neurable
nav: Providers
network: true
overview: 'Neurable publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Core API, OIDC API, Open API, and 2 more. Tagged areas include Neurotechnology, Brain-Computer Interface, EEG, Neuroscience, and Wearables.


  The Neurable catalog on APIs.io includes 1 Spectral governance ruleset.


  Neurable''s developer surface includes engineering blog, support, authentication, and 21 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Neurable API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: neurable-rules
scopes:
- name: Neurable Scopes
  scope_count: 5
  slug: neurable-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 47.1
    developer_ergonomics: 27.3
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 35.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 40.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neurable/neurable-2026-10-11T111528.png
security:
- kind: authentication
  name: Neurable Authentication
  slug: neurable-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Neurable Domain Security
  slug: neurable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: neurable-authenticate-oidc
  slug: neurable-authenticate-oidc
  url: https://artifacts.apis.io/neurable/skills/neurable-authenticate-oidc.md
- name: neurable-download-eeg-recording
  slug: neurable-download-eeg-recording
  url: https://artifacts.apis.io/neurable/skills/neurable-download-eeg-recording.md
- name: neurable-issue-headset-license
  slug: neurable-issue-headset-license
  url: https://artifacts.apis.io/neurable/skills/neurable-issue-headset-license.md
- name: neurable-upload-eeg-recording
  slug: neurable-upload-eeg-recording
  url: https://artifacts.apis.io/neurable/skills/neurable-upload-eeg-recording.md
slug: neurable
tags:
- Neurotechnology
- Brain-Computer Interface
- EEG
- Neuroscience
- Wearables
- biosignals
- Hardware
- Consumer Electronics
- Research Tools
- Cognitive Analytics
- Health Data
- OAuth
- Authentication
website: https://www.neurable.com/
---

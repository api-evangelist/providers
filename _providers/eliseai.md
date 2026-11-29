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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.eliseai.com/
- group: operate
  title: ''
  type: Support
  url: https://support.meetelise.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://eliseai.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.meetelise.com/
- group: start
  title: ''
  type: SignUp
  url: https://eliseai.com/oneai/book-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eliseai.com/policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eliseai.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eliseai.com/
- group: auth
  href: https://artifacts.apis.io/eliseai/authentication/eliseai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eliseai-authentication.yml
- group: other
  href: https://artifacts.apis.io/eliseai/authentication/eliseai-authentication.yml
  title: ''
  type: OpenIDConnect
  url: authentication/eliseai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eliseai/scopes/eliseai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eliseai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/eliseai/well-known/eliseai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eliseai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eliseai/security/eliseai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eliseai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/eliseai/privacy/eliseai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eliseai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eliseai/compliance/eliseai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eliseai-compliance.yml
created: '2026-07-17'
description: EliseAI is an agentic AI platform that automates communications and operations for the housing and healthcare industries. For property management it offers LeasingAI, ResidentAI, EliseCRM, VoiceAI, AI-guided tours, and automation for maintenance, renewals, move-in, delinquency, lease audits and fee transparency across SMS, email, chat and voice channels. For healthcare, its HealthAI automates patient scheduling, intake and communication with HIPAA and SOC 2 Type II compliance. Elise integrates with leading PMS, CRM, EHR and RCM systems. API and integration access is provisioned through the EliseAI developer portal; the company does not publish a self-serve public OpenAPI. This profile was surfaced as a venture portfolio company and enriched by the API Evangelist pipeline.
image: https://cdn.prod.website-files.com/63cc1eef179b054a9306598d/63cc1eef179b051c8e0659d0_EliseAI.svg
layout: provider
modified: '2026-07-19'
name: EliseAI
nav: Providers
network: true
overview: 'EliseAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, Property Management, and Real Estate.


  EliseAI''s developer surface includes support, engineering blog, signup flow, authentication, and 11 more developer resources.'
random_paper: 4
scopes:
- name: EliseAI Scopes
  scope_count: 14
  slug: eliseai-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 12.1
      score: 23.5
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eliseai/eliseai-2026-10-11T185647.png
security:
- kind: authentication
  name: EliseAI Authentication
  slug: eliseai-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: EliseAI Domain Security
  slug: eliseai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EliseAI Trust Center
  slug: eliseai-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
slug: eliseai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Property Management
- Real Estate
- Healthcare
- Leasing
- Voice AI
- Automation
- CRM
website: https://www.eliseai.com/
---

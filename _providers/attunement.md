---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server advertised by Attunement's own OAuth protected-resource metadata (https://app.attunementclinical.com/.well-known/oauth-protected-resource, resource_name "Attunemen
  name: Attunement Report Writing MCP Server
  slug: attunement-report-writing-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/attunement/authentication/attunement-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attunement-authentication.yml
- group: auth
  href: https://artifacts.apis.io/attunement/scopes/attunement-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/attunement-scopes.yml
- group: design
  href: https://artifacts.apis.io/attunement/conformance/attunement-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attunement-conformance.yml
- group: agent
  href: https://artifacts.apis.io/attunement/well-known/attunement-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attunement-well-known.yml
- group: other
  href: https://artifacts.apis.io/attunement/hosts/attunement-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attunement-hosts.yml
- group: auth
  href: https://artifacts.apis.io/attunement/security/attunement-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attunement-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attunementclinical.com/
- group: company
  title: ''
  type: Blog
  url: https://attunementclinical.com/blog
- group: operate
  title: ''
  type: Support
  url: https://attunementclinical.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attunementclinical.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.attunementclinical.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.attunementclinical.com
created: '2026-12-09'
description: 'Attunement is a San Francisco company (Y Combinator backed, founded 2024) that prepares medical cases: it extracts, reconciles and structures behavioral health and medical records from any source into a source-traced, review-ready case file, giving clinicians, medical-legal reviewers, operators and AI systems a single accurate picture of the patient. Its HIPAA-compliant web application is offered at attunementclinical.com (the attunement.ai domain redirects there).'
image: https://framerusercontent.com/images/oXE39IZI3moYeEXJYfZY4xCx6Q.png
layout: provider
mcp_servers:
- description: ''
  name: Attunement MCP Server
  slug: mcp
modified: '2026-12-09'
name: Attunement
nav: Providers
network: true
overview: 'Attunement is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Records, Behavioral Health, and Clinical Documentation.


  Attunement''s developer surface includes authentication, engineering blog, support, signup flow, and 8 more developer resources.'
plans:
- name: Attunement Plans Pricing
  plan_count: 0
  slug: attunement-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Attunement Rate Limits
  slug: attunement-rate-limits
scopes:
- name: Attunement Scopes
  scope_count: 4
  slug: attunement-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Attunement Authentication
  slug: attunement-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Attunement Domain Security
  slug: attunement-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: attunement
tags:
- Company
- Healthcare
- Medical Records
- Behavioral Health
- Clinical Documentation
- Artificial Intelligence
- Medical-Legal
website: https://attunementclinical.com/
---

---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ruli/well-known/ruli-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ruli-help-security.txt
- group: other
  href: https://artifacts.apis.io/ruli/vendors/ruli-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ruli-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ruli.ai/security
- group: auth
  href: https://artifacts.apis.io/ruli/security/ruli-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ruli-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ruli/security/ruli-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ruli-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ruli/well-known/ruli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ruli-well-known.yml
- group: other
  href: https://artifacts.apis.io/ruli/hosts/ruli-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruli-hosts.yml
- group: build
  href: https://artifacts.apis.io/ruli/integrations/ruli-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ruli-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.ruli.ai/
- group: auth
  href: https://artifacts.apis.io/ruli/security/ruli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ruli.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.ruli.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://help.ruli.ai/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ruli.ai/en/collections/17878906-welcome-to-ruli-ai
- group: auth
  title: ''
  type: Security
  url: https://www.ruli.ai/security
- group: other
  title: ''
  type: Leadership
  url: https://www.ruli.ai/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ruli.ai/platformtermsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ruli.ai/platformprivacynotice
- group: start
  title: ''
  type: Login
  url: https://app.ruli.ai/sign-in
- group: operate
  title: ''
  type: Contact
  url: https://www.ruli.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/103808824
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.ruli.ai/en/collections/17878920-product-updates
coverage:
  checked: '2026-12-23'
  detail: Ruli sells a demo-gated legal AI web app, Word extension and connectors; its site, help center and legal pages describe no public API, no OpenAPI/GraphQL/MCP was found on www/app/help/api.ruli.ai, and api.ruli.ai does not resolve.
  evidence:
  - status: 200
    url: https://www.ruli.ai/platform/integrations
  - status: 200
    url: https://help.ruli.ai/en/
  - status: 404
    url: https://www.ruli.ai/llms.txt
  - status: 0
    url: https://api.ruli.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Ruli (Ruli, Inc., Austin, Texas) is a legal AI platform for in-house legal teams: legal research citing US, EU, UK and rest-of-world sources, contract review and redlining grounded in a team''s playbooks, regulatory horizon monitoring, tabular review across large contract sets, a contract repository, an assistant and a Microsoft Word extension. It connects to workplace tools such as Google Workspace, Microsoft 365, Salesforce, Slack and DocuSign. Ruli does not publish a public developer API.'
image: https://framerusercontent.com/assets/qWfx3ClorwhpygcLJh8t2DyK0.png
layout: provider
modified: '2026-12-23'
name: Ruli
nav: Providers
network: true
overview: 'Ruli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal AI, In-House Legal, Contract Review, Regulatory Monitoring, and Legal Research.


  Ruli''s developer surface includes documentation, engineering blog, support, getting-started guide, changelog, and 17 more developer resources.'
plans:
- name: Ruli Plans Pricing
  plan_count: 0
  slug: ruli-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 22.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruli Domain Security
  slug: ruli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ruli Vulnerability Disclosure
  slug: ruli-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Ruli Trust Center
  slug: ruli-trust-center
  summary_line: SOC 2 Type 2
slug: ruli
tags:
- Legal AI
- In-House Legal
- Contract Review
- Regulatory Monitoring
- Legal Research
- Document Repository
- Enterprise Security
website: https://www.ruli.ai/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.flowengineering.com/blog
- group: company
  title: ''
  type: Website
  url: https://flowengineering.com
- group: docs
  title: ''
  type: Documentation
  url: https://flowengineering.com/handbook/iterative-systems-engineering/volume-1
- group: commercial
  title: ''
  type: Pricing
  url: https://flowengineering.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.flowengineering.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://app.flowengineering.com/sign-in
- group: operate
  title: ''
  type: Support
  url: mailto:contact@flowengineering.com
- group: build
  title: ''
  type: Integrations
  url: https://flowengineering.com/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://flow-engineering.productlane.com/changelog
- group: operate
  href: https://artifacts.apis.io/flow/changelog/flow-changelog.yml
  title: Flow changelog (harvested)
  type: ChangeLog
  url: changelog/flow-changelog.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowengineering.com/privacy-and-cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://flowengineering.com/careers
- group: auth
  title: ''
  type: Compliance
  url: https://flowengineering.com/security
- group: auth
  href: https://artifacts.apis.io/flow/security/flow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flow/security/flow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flowengineer/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Flow_Engineer
- group: other
  href: https://artifacts.apis.io/flow/privacy/flow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flow/compliance/flow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flow-compliance.yml
created: '2026-07-17'
description: Flow (Flow Engineering, operated by TRC Space Ltd) is a requirements-management platform built for hardware and systems engineering teams. It centers on a Systems Graph that connects requirements, design artifacts, tests, and components, with AI agents that continuously align CAD, simulation, code, and test — automating impact analysis, budget tracking, and compliance checking. Flow supports branching and merging of requirement baselines, iterative build gates, and an integration ecosystem spanning CAD (Onshape, Fusion 360, Siemens NX), simulation (Ansys), and dev tools (GitHub, GitLab, Jira, Linear, Slack, Notion, Confluence). It is SOC 2 Type II, NIST 800-171, and ITAR/EAR aligned with self-hosted and AWS GovCloud options. A first-party API exists (referenced in the changelog) but is gated behind login with no publicly published OpenAPI or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flow.png
layout: provider
modified: '2026-10-06'
name: Flow
nav: Providers
network: true
overview: 'Flow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Requirements Management, Systems Engineering, Hardware Engineering, and PLM.


  Flow''s developer surface includes engineering blog, documentation, pricing, signup flow, support, changelog, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow/flow-2026-07-25T214826.png
security:
- kind: domain-security
  name: Flow Domain Security
  slug: flow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Flow Trust Center
  slug: flow-trust-center
  summary_line: SOC 2 Type II, NIST 800-171, ITAR/EAR, GDPR
slug: flow
tags:
- Company
- Requirements Management
- Systems Engineering
- Hardware Engineering
- PLM
- Engineering
- Compliance
- AI Agents
website: https://flowengineering.com
---

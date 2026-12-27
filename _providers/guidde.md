---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/guidde/plans/guidde-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guidde-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://guidde.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guidde.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.guidde.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.guidde.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.guidde.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.guidde.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.guidde.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guidde.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.guidde.com/integrations
- group: auth
  title: ''
  type: Security
  url: https://www.guidde.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.guidde.com/security
- group: design
  href: https://artifacts.apis.io/guidde/conformance/guidde-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guidde-conformance.yml
- group: auth
  href: https://artifacts.apis.io/guidde/security/guidde-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guidde-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guidde/security/guidde-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guidde-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guidde/security/guidde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidde-domain-security.yml
- group: other
  href: https://artifacts.apis.io/guidde/privacy/guidde-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/guidde-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/guidde/compliance/guidde-compliance.yml
  title: ''
  type: Attestations
  url: compliance/guidde-compliance.yml
created: '2026-07-17'
description: Guidde is an AI-powered digital adoption and knowledge-capture platform that turns any on-screen workflow into professional step-by-step video documentation and how-to guides. Its Magic Capture browser extension, desktop, and mobile apps record a process, then AI generates a structured script, an AI voiceover (200+ voices), and an editable walkthrough that teams can translate into 50+ languages and embed wherever work happens. Guidde targets onboarding, customer education, support deflection, and internal process documentation for enterprises, and integrates with tools like Slack, Zendesk, Confluence, Notion, Salesforce, SharePoint, and ServiceNow. Guidde is backed by Norwest Venture Partners. This profile was enriched by the API Evangelist pipeline; Guidde does not currently publish a public developer API.
image: https://cdn.prod.website-files.com/610004329b339defd1cf0578/699ef4e08aa02a9a1da6d775_Web_Thumbnail_01%20(1).jpg
layout: provider
modified: '2026-07-19'
name: Guidde
nav: Providers
network: true
overview: 'Guidde is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documentation, Video, Digital Adoption, and Knowledge Management.


  Guidde''s developer surface includes pricing, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Guidde Plans Pricing
  plan_count: 6
  slug: guidde-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 24.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guidde/guidde-2026-07-25T220417.png
security:
- kind: domain-security
  name: Guidde Domain Security
  slug: guidde-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guidde Vulnerability Disclosure
  slug: guidde-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Guidde Trust Center
  slug: guidde-trust-center
  summary_line: SOC 2, GDPR
slug: guidde
tags:
- Company
- Documentation
- Video
- Digital Adoption
- Knowledge Management
- Training
- Onboarding
- Screen Recording
- Artificial Intelligence
- Software-as-a-Service
- Enterprise
website: https://guidde.com
---

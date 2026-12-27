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
  type: Website
  url: https://www.edsights.com/
- group: start
  title: ''
  type: Login
  url: https://app.edsights.io/
- group: company
  title: ''
  type: Blog
  url: https://www.edsights.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edsights.com/general-privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.edsights.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edsights
- group: auth
  href: https://artifacts.apis.io/edsights/security/edsights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edsights-domain-security.yml
- group: other
  href: https://artifacts.apis.io/edsights/privacy/edsights-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edsights-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edsights/compliance/edsights-compliance.yml
  title: ''
  type: Attestations
  url: compliance/edsights-compliance.yml
created: '2026-07-17'
description: EdSights is a student voice and engagement platform for higher education. It pairs an AI-powered SMS chatbot with real-time analytics to collect continuous feedback from students, surface persistence and well-being risk, and flag individuals who need staff intervention. Its Student Voice Score (SVS) benchmarks student satisfaction the way NPS benchmarks customers, and institutional dashboards help retention, advising, and student-success teams act on that feedback throughout the academic journey. EdSights serves 290+ colleges and universities and connects to campus systems — Banner SIS, Slate, Salesforce, Starfish, EAB Navigate360, and Pharos — via SFTP data feeds. The company is Techstars-backed. As of this profile EdSights exposes no public developer API, OpenAPI specification, SDKs, or webhooks; integration is data-file (SFTP) based, so most API-artifact enrichment is not applicable.
image: https://cdn.prod.website-files.com/6644271adb6d248ebe3108d8/66ad04784d9d2e9ea630b768_EdSightsOpengraphImage.png
layout: provider
modified: '2026-07-19'
name: EdSights
nav: Providers
network: true
overview: 'EdSights is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Higher Education, Student Success, and Retention.


  EdSights'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 12.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edsights/edsights-2026-07-25T212902.png
security:
- kind: domain-security
  name: EdSights Domain Security
  slug: edsights-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EdSights Trust Center
  slug: edsights-trust-center
  summary_line: trust center published
slug: edsights
tags:
- Company
- Education
- Higher Education
- Student Success
- Retention
- Chatbots
- SMS
- Conversational AI
- Analytics
- EdTech
website: https://www.edsights.com/
---

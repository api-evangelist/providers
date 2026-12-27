---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://mentorspaces.com/
- group: auth
  href: https://artifacts.apis.io/mentor-spaces/security/mentor-spaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentor-spaces-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mentor-spaces/llms/mentor-spaces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentor-spaces-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://mentorspaces.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.east.mentorspaces.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentorspaces.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentorspaces.com/terms-of-service
- group: other
  href: https://artifacts.apis.io/mentor-spaces/privacy/mentor-spaces-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mentor-spaces-privacy-policy.yml
created: '2026-07-17'
description: Mentor Spaces is a structured mentorship platform that helps nonprofits, universities, and companies launch, manage, and measure mentorship programs at scale. The software handles automated mentor-mentee matching, scheduling, communication, and real-time outcome tracking so organizations can secure and renew grant funding with funder-ready impact reports, improve student persistence and career outcomes, engage alumni in time-bound structured mentorship, and run skills-based volunteering and corporate CSR/ESG programs. A public developer API and custom integrations are offered only on the enterprise Thrive tier (with SSO); no public API documentation is published. Founded by Chris Motley and backed by Techstars.
image: https://mentorspaces.com/og-image.png
layout: provider
modified: '2026-07-20'
name: Mentor Spaces
nav: Providers
network: true
overview: 'Mentor Spaces is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mentorship, Non-Profit, Education, and Volunteering.


  Mentor Spaces'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentor-spaces/mentor-spaces-2026-08-07T172535.png
security:
- kind: domain-security
  name: Mentor Spaces Domain Security
  slug: mentor-spaces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mentor-spaces
tags:
- Company
- Mentorship
- Non-Profit
- Education
- Volunteering
- Impact Measurement
- Workforce Development
website: https://mentorspaces.com/
---

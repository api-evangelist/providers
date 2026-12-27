---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://holbertonschool.com/'', ''status'': 301, ''note'': ''declared website redirects to https://hbtn.dev/ — a different registrable domain (holbertonschool.com -> hbtn.dev), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/holberton-school/security/holberton-school-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holberton-school-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/holberton-school/llms/holberton-school-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holberton-school-llms.txt
- group: company
  title: ''
  type: Website
  url: https://holbertonschool.com/
- group: company
  title: ''
  type: Blog
  url: https://hbtn.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://hbtn.dev/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hbtn.dev/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hbtn.dev/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holbertonschool
- group: commercial
  href: https://artifacts.apis.io/holberton-school/terms/holberton-school-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/holberton-school-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/holberton-school/privacy/holberton-school-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/holberton-school-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/holberton-school/eligibility/holberton-school-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/holberton-school-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/holberton-school/data-license/holberton-school-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/holberton-school-data-license.yml
created: '2026-07-17'
description: Holberton School is a Silicon Valley-born technology education company that trains software and AI engineers through project-based, peer-driven learning rather than traditional lectures. Students build real applications from day one, using AI as a learning partner while developing the collaboration and problem-solving skills employers need, and the school reports a 92% employment rate among alumni. Holberton operates campuses and partner programs globally and delivers curriculum in software engineering, AI/machine learning, cybersecurity, and cloud. It is tracked in the API Evangelist network as a portfolio company of Partech; the school publishes no public developer API, SDK, or well-known discovery surface at this time.
image: https://cdn.prod.website-files.com/68cd10f19740f79ae42aab7a/68ff76db24a1c7acfe08e5b1_holberton-logo.png
layout: provider
modified: '2026-07-19'
name: Holberton School
nav: Providers
network: true
overview: 'Holberton School is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Software Engineering, and Artificial Intelligence.


  Holberton School''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holberton-school/holberton-school-2026-07-25T221316.png
security:
- kind: domain-security
  name: Holberton School Domain Security
  slug: holberton-school-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holberton-school
tags:
- Company
- Consumer
- Education
- Software Engineering
- Artificial Intelligence
- Coding Bootcamp
- Training
website: https://holbertonschool.com/
---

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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bayesimpact.org/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bayesimpact.org/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bayesimpact/bob-emploi/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/bayesimpact/bob-emploi/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.bayesimpact.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bayesimpact
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bayesimpact/bob-emploi
- group: company
  title: ''
  type: Blog
  url: https://bayesimpact.github.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bayesimpact.org/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bayesimpact.org/legal-notices/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@bayesimpact.org
- group: other
  href: https://artifacts.apis.io/bayes-impact/grpc/_index.yml
  title: Bob Emploi Protobuf data model
  type: Protobuf
  url: grpc/_index.yml
- group: auth
  href: https://artifacts.apis.io/bayes-impact/security/bayes-impact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayes-impact-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bayes-impact/llms/bayes-impact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bayes-impact-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bayes-impact/terms/bayes-impact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bayes-impact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bayes-impact/privacy/bayes-impact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bayes-impact-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bayes-impact/data-license/bayes-impact-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bayes-impact-data-license.yml
created: '2026-07-17'
description: Bayes Impact is a nonprofit organization that builds open-source AI and data-science tools for public services, governments, and nonprofits, with a mission to empower people in need and those who help them. Surfaced through Y Combinator, it has served over 10 million beneficiaries across three continents. Its flagship open-source project, Bob (formerly Bob Emploi), delivers personalized, data-driven career and job-search advice to jobseekers through a Python/Flask RESTful JSON API whose data structures are defined in Protocol Buffers. Other projects include the Bayes Platform agent framework for public services, the Encompass geographic-access analysis tool, and a range of civic data-science tooling.
image: https://avatars.githubusercontent.com/u/7692453?v=4
layout: provider
modified: '2026-10-06'
name: Bayes Impact
nav: Providers
network: true
overview: 'Bayes Impact is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Artificial Intelligence, Data Science, and Public Services.


  Bayes Impact''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    - against: base
      contribution: -2.03
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayes-impact/bayes-impact-2026-07-25T202446.png
security:
- kind: domain-security
  name: Bayes Impact Domain Security
  slug: bayes-impact-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bayes-impact
tags:
- Company
- Non-Profit
- Artificial Intelligence
- Data Science
- Public Services
- Civic Tech
- Employment
- Open Source
- Protobuf
website: https://www.bayesimpact.org
---

---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Quanum Data Exchange is Quest's interoperability service for delivering laboratory and diagnostic results into electronic health record systems, enabling integrated ordering and resulting workflows ac
  name: Quanum Data Exchange
  slug: quanum-data-exchange
- description: Quanum eLabs is a web-based laboratory ordering and results delivery service that integrates with provider workflows so clinicians can submit orders, track samples, and review Quest results electronic
  name: Quanum eLabs
  slug: quanum-elabs
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/quest-diagnostics/plans/quest-diagnostics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quest-diagnostics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quest-diagnostics/rate-limits/quest-diagnostics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quest-diagnostics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quest-diagnostics/finops/quest-diagnostics-finops.yml
  title: ''
  type: FinOps
  url: finops/quest-diagnostics-finops.yml
- group: auth
  href: https://artifacts.apis.io/quest-diagnostics/security/quest-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quest-diagnostics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quest-diagnostics
- group: company
  title: ''
  type: Website
  url: https://www.questdiagnostics.com
- group: other
  title: ''
  type: Healthcare Professionals
  url: https://www.questdiagnostics.com/healthcare-professionals
- group: other
  title: ''
  type: Business Solutions
  url: https://www.questdiagnostics.com/business-solutions
- group: other
  title: ''
  type: MyQuest
  url: https://myquest.questdiagnostics.com/
- group: other
  title: ''
  type: Quest Health
  url: https://www.questhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://newsroom.questdiagnostics.com/
created: '2026-03-21'
description: Quest Diagnostics is a Fortune 500 company and the world's leading provider of diagnostic information services that patients and doctors can rely on to make better healthcare decisions. Quest operates 2,000+ patient service centers, performs 200+ million tests annually, and supplies its Quanum family of solutions for connecting laboratories, EHR systems, and health plans.
finops:
- has_sources: true
  method: generated
  name: Quest Diagnostics Finops
  primary_unit: ''
  service_category: Healthcare
  slug: quest-diagnostics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quest-diagnostics.png
layout: provider
modified: '2026-04-28'
name: Quest Diagnostics
nav: Providers
network: true
overview: 'Quest Diagnostics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Fortune 500, Healthcare, Laboratory, and Lab Services.


  Quest Diagnostics'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Quest Diagnostics Plans Pricing
  plan_count: 1
  slug: quest-diagnostics-plans-pricing
press:
- date: ''
  title: Quest Diagnostics to Acquire PathAI ...
  url: https://www.pathai.com/resources/quest-diagnostics-acquire-pathai-diagnostics
- date: ''
  title: Quest Diagnostics to Collaborate with Google Cloud ...
  url: https://www.prnewswire.com/news-releases/quest-diagnostics-to-collaborate-with-google-cloud-to-streamline-data-and-personalize-customer-experiences-using-generative-ai-302403989.html
- date: ''
  title: Automation and artificial intelligence are reshaping the ...
  url: https://www.questdiagnostics.com/business-solutions/hospitals-health-systems/thoughtlab/automation-and-artificial-intelligence-are-reshaping-the-diagnostic-laboratory
- date: ''
  title: We are excited to introduce Quest AI Companion, a new AI ...
  url: https://www.facebook.com/questdiagnostics/posts/we-are-excited-to-introduce-quest-ai-companion-a-new-ai-powered-chat-feature-des/1378300181005872/
- date: ''
  title: Quest Diagnostics Introduces AI Companion to Help ...
  url: https://newsroom.questdiagnostics.com/2026-03-02-Quest-Diagnostics-Introduces-AI-Companion-to-Help-Patients-Understand-and-Act-on-Lab-Test-Results
random_paper: 23
rate_limits:
- limit_count: 1
  name: Quest Diagnostics Rate Limits
  slug: quest-diagnostics-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 7.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quest-diagnostics/quest-diagnostics-2026-06-20T192427.png
security:
- kind: domain-security
  name: Quest Diagnostics Domain Security
  slug: quest-diagnostics-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: quest-diagnostics
tags:
- Diagnostics
- Fortune 500
- Healthcare
- Laboratory
- Lab Services
website: https://www.questdiagnostics.com
---

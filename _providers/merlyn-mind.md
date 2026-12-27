---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/merlyn-mind/plans/merlyn-mind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merlyn-mind-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/merlyn-mind/rate-limits/merlyn-mind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/merlyn-mind-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/merlyn-mind/security/merlyn-mind-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/merlyn-mind-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/merlyn-mind/security/merlyn-mind-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/merlyn-mind-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/merlyn-mind/conformance/merlyn-mind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merlyn-mind-conformance.yml
- group: auth
  href: https://artifacts.apis.io/merlyn-mind/security/merlyn-mind-trust-center.yml
  title: ''
  type: Compliance
  url: security/merlyn-mind-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/merlyn-mind/llms/merlyn-mind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merlyn-mind-llms.txt
- group: auth
  href: https://artifacts.apis.io/merlyn-mind/security/merlyn-mind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/merlyn-mind-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/merlyn-mind/security/merlyn-mind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merlyn-mind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merlyn.org/
- group: company
  title: ''
  type: Blog
  url: https://www.merlyn.org/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.merlyn.org/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://merlynorigin.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://portal.merlyn.org/
- group: start
  title: ''
  type: Console
  url: https://manage.merlyn.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.merlyn.org/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.merlyn.org/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MerlynMind
- group: commercial
  href: https://artifacts.apis.io/merlyn-mind/terms/merlyn-mind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merlyn-mind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merlyn-mind/privacy/merlyn-mind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merlyn-mind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merlyn-mind/eligibility/merlyn-mind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merlyn-mind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/merlyn-mind/ai-preferences/merlyn-mind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/merlyn-mind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/merlyn-mind/data-license/merlyn-mind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merlyn-mind-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Merlyn Mind sells Merlyn Origin and Merlyn Display as finished classroom products and runs no developer program at all — its 97-URL sitemap contains no developer, docs or API page, and developer/docs/api.merlyn.org do not resolve; the only REST API it operates, web.rest-api.merlyn.org, is an undocumented AWS API Gateway backing its own console and teacher portal that answers every anonymous request with 403 "Missing Authentication Token".
  evidence:
  - status: 200
    url: https://www.merlyn.org/sitemap.xml
  - status: 403
    url: https://web.rest-api.merlyn.org/openapi.json
  - status: 404
    url: https://www.merlyn.org/llms.txt
  - status: 404
    url: https://www.merlyn.org/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Merlyn Mind is a New York-based deep-tech generative AI company, founded in 2018, that builds domain-specific AI for K-12 education. Its products are Merlyn Origin, a software AI assistant that runs on a teacher''s classroom computer, and Merlyn Display, the same assistant embedded in interactive flat panels from partners such as Promethean and Newline. The company trained its own education-specific large language models and published several of them openly on Hugging Face (merlyn-education-safety, merlyn-education-corpus-qa, merlyn-education-teacher-assistant), and runs an AI Labs research group that publishes at NeurIPS and other conferences. Merlyn integrates with classroom tooling including the Canvas LMS. Merlyn Mind was acquired by Mynd.ai, Inc. (NYSE American, MYND), the parent of Promethean, in a deal completed 9 September 2025, and continues to operate under the merlyn.org brand with offices in New York, Irvine and Bangalore. Merlyn Mind publishes no public developer
  program: there is no developer portal, no API reference, no SDK and no machine-readable contract.'
image: https://cdn.prod.website-files.com/653ff772c8cabb196596168a/653ff772c8cabb196596191e_merlynorg.svg
layout: provider
modified: '2026-08-25'
name: Merlyn Mind
nav: Providers
network: true
overview: 'Merlyn Mind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and K-12.


  Merlyn Mind''s developer surface includes engineering blog, support, developer console, and 20 more developer resources.'
plans:
- name: Merlyn Mind Plans Pricing
  plan_count: 0
  slug: merlyn-mind-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Merlyn Mind Rate Limits
  slug: merlyn-mind-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 18.4
      score: 29.0
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merlyn-mind/merlyn-mind-2026-09-02T150524.png
security:
- kind: domain-security
  name: Merlyn Mind Domain Security
  slug: merlyn-mind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Merlyn Mind Vulnerability Disclosure
  slug: merlyn-mind-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Merlyn Mind Trust Center
  slug: merlyn-mind-trust-center
  summary_line: SOC 2, SOC 3
slug: merlyn-mind
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- K-12
- LLM
- Voice Assistant
- Classroom Technology
- Machine Learning
- Responsible AI
website: https://www.merlyn.org/
---

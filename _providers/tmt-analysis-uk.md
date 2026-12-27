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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for TMT ID services such as Verify, Authenticate, Score, Live, Velocity, TeleShield, Atlas. Documented at the Developers portal.
  name: TMT ID API
  slug: tmt-id-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://tmtid.com/responsible-vulnerability-disclosure-policy/
- group: agent
  href: https://artifacts.apis.io/tmt-analysis-uk/llms/tmt-analysis-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tmt-analysis-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/tmt-analysis-uk/well-known/tmt-analysis-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tmt-analysis-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/tmt-analysis-uk/well-known/tmt-analysis-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tmt-analysis-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/tmt-analysis-uk/hosts/tmt-analysis-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tmt-analysis-uk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tmtid.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tmtid.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tmtid.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tmtid.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://tmtid.com/solutions/onboarding/
- group: auth
  href: https://artifacts.apis.io/tmt-analysis-uk/security/tmt-analysis-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tmt-analysis-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tmt-analysis-uk/security/tmt-analysis-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tmt-analysis-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tmtid.com
created: '2026-12-25'
description: TMT Analysis UK is a UK‑based analytics consultancy that specializes in telecommunications, media and technology market research. It provides data‑driven insights, competitive benchmarking, and strategic advisory services to help clients navigate the rapidly evolving TMT sector. The firm leverages proprietary datasets, industry expertise, and advanced analytical techniques to deliver actionable recommendations for business development, investment decisions, and policy formulation.
image: https://tmtid.com/wp-content/uploads/2024/03/Home-Page-Image-2.png
layout: provider
modified: '2026-12-25'
name: TMT Analysis UK
nav: Providers
network: true
overview: 'TMT Analysis UK is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Number Intelligence, Identity Verification, Fraud Prevention, Authentication, and Telecom Data.


  TMT Analysis UK''s developer surface includes getting-started guide and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TMT Analysis UK Domain Security
  slug: tmt-analysis-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TMT Analysis UK Vulnerability Disclosure
  slug: tmt-analysis-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tmt-analysis-uk
tags:
- Mobile Number Intelligence
- Identity Verification
- Fraud Prevention
- Authentication
- Telecom Data
- KYC
- Age Assurance
website: https://tmtid.com
---

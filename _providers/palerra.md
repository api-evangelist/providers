---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://palerra.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.oracle.com/corporate/acquisitions/palerra/index.html — a different registrable domain (palerra.com -> oracle.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  href: https://artifacts.apis.io/palerra/vendors/palerra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/palerra-vendors.yml
- group: other
  href: https://artifacts.apis.io/palerra/hosts/palerra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/palerra-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/portal/
- group: start
  title: ''
  type: SignUp
  url: https://profile.oracle.com/myprofile/account/create-account.jspx
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/cloud-security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: auth
  href: https://artifacts.apis.io/palerra/security/palerra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palerra-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/palerra
- group: company
  title: ''
  type: Website
  url: https://palerra.com
coverage:
  checked: '2026-11-25'
  detail: Palerra was acquired by Oracle in 2016; palerra.com 301-redirects to an Oracle acquisition page and on to oracle.com cloud security, and no Palerra API, docs host or contract answers on any probed host.
  evidence:
  - status: 301
    url: https://palerra.com
  - status: 200
    url: https://www.oracle.com/security/cloud-security/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Palerra, Inc. was a Santa Clara, California cloud security company whose LORIC platform delivered Cloud Access Security Broker (CASB) capabilities: automated security monitoring, threat detection, configuration management, and compliance across SaaS and IaaS environments such as Salesforce, AWS, Microsoft Office 365, ServiceNow, and Box. Backed by Norwest Venture Partners and Wing Venture Capital, Palerra was acquired by Oracle in September 2016 and folded into the Oracle CASB Cloud Service. The palerra.com domain now redirects to Oracle''s cloud security portal, and no independent public API, developer portal, or machine-readable specification remains.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/palerra.png
layout: provider
modified: '2026-08-21'
name: Palerra
nav: Providers
network: true
overview: 'Palerra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, CASB, and SaaS Security.


  Palerra''s developer surface includes support, signup flow, documentation, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palerra/palerra-2026-08-07T191315.png
security:
- kind: domain-security
  name: Palerra Domain Security
  slug: palerra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: palerra
tags:
- Company
- Security
- Cloud Security
- CASB
- SaaS Security
- Compliance
- Acquired
website: https://palerra.com
---

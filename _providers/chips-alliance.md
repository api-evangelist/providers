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
    agent_skills: partial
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/chips-alliance/plans/chips-alliance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chips-alliance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chips-alliance/rate-limits/chips-alliance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chips-alliance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chips-alliance/finops/chips-alliance-finops.yml
  title: ''
  type: FinOps
  url: finops/chips-alliance-finops.yml
- group: auth
  href: https://artifacts.apis.io/chips-alliance/security/chips-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chips-alliance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chipsalliance.org
- group: other
  title: ''
  type: Projects
  url: https://chipsalliance.org/projects/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chipsalliance
- group: other
  title: Linux Foundation
  type: ParentOrganization
  url: https://www.linuxfoundation.org/
- group: start
  title: ''
  type: MemberPortal
  url: https://members.chipsalliance.org
- group: other
  title: ''
  type: MailingLists
  url: https://lists.chipsalliance.org/g/main/subgroups
- group: company
  title: ''
  type: Blog
  url: https://chipsalliance.org/news/
- group: other
  title: ''
  type: Events
  url: https://chipsalliance.org/events/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/chipsalliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chips-alliance/
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: auth
  title: ''
  type: AntitrustPolicy
  url: https://chipsalliance.org/antitrust-policy/
- group: other
  title: Projects
  type: Projects
  url: ''
- group: other
  title: MemberTiers
  type: MemberTiers
  url: ''
- group: other
  title: Workgroups
  type: Workgroups
  url: ''
- group: other
  title: Standards
  type: Standards
  url: ''
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chipsalliance/mjolnir
created: '2026-03-16'
description: CHIPS Alliance is a Linux Foundation project (founded in 2019) that develops open-source hardware (silicon) and tools, including CPUs, SoC subsystems, peripherals, IP blocks, and FPGA tooling. The Alliance fosters collaboration among 50+ member organizations across industry (AMD, Antmicro, Google, Microsoft, SiFive, Intel, Nvidia, Cisco, Synopsys, Microchip, SanDisk and others) and academia (Berkeley, Stanford, MIT, and more) to lower the cost of hardware design, accelerate innovation in silicon, and provide an open and accessible alternative to proprietary EDA flows. CHIPS Alliance hosts more than a dozen technical projects including Chisel (Hardware Construction Language), F4PGA, Caliptra (Root of Trust), VeeR (RISC-V cores), Surelog/UHDM (SystemVerilog parsing), and the FPGA Interchange format. The Alliance does not publish a centralized REST API; technical assets are distributed via GitHub repositories under github.com/chipsalliance and member-driven mailing lists.
features:
- name: Open Source Silicon Design
- name: Open Source FPGA Toolchains
- name: Open Hardware Construction Languages (Chisel)
- name: SystemVerilog Parsing and Tooling
- name: Open RISC-V Cores
- name: Hardware Root of Trust (Caliptra, OpenPRoT)
- name: FPGA Interchange Format Standardization
- name: Cross-Industry Collaboration
finops:
- has_sources: false
  method: generated
  name: CHIPS Alliance Finops
  primary_unit: request
  service_category: API
  slug: chips-alliance-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chips-alliance.png
layout: provider
modified: '2026-07-25'
name: CHIPS Alliance
nav: Providers
network: true
overview: 'CHIPS Alliance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Chisel, EDA, FPGA, Hardware, and Linux Foundation.


  CHIPS Alliance''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: CHIPS Alliance Plans Pricing
  plan_count: 3
  slug: chips-alliance-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: CHIPS Alliance Rate Limits
  slug: chips-alliance-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chips-alliance/chips-alliance-2026-06-20T174320.png
security:
- kind: domain-security
  name: CHIPS Alliance Domain Security
  slug: chips-alliance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chips-alliance
tags:
- Chisel
- EDA
- FPGA
- Hardware
- Linux Foundation
- Open Hardware
- Open Source
- RISC-V
- SiFive
- Silicon
- SOC
- System Verilog
use_cases:
- name: Open Source CPU/SoC Design
- name: FPGA Toolchain Development
- name: SystemVerilog Linting and Compilation
- name: Hardware Security Root of Trust
- name: RISC-V IP Verification
- name: EDA Tool Interoperability
- name: Academic Hardware Research
- name: Industry-Academia Hardware Collaboration
website: https://chipsalliance.org
---

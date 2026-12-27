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
- description: The U.S. Cyber Command Cyber National Mission Force (CNMF) shares unclassified malware samples on VirusTotal via the CYBERCOM_Malware_Alert account. This public threat intelligence sharing program pos
  name: CNMF Malware Sharing via VirusTotal
  slug: cnmf-virustotal-malware-sharing
- description: Public news releases, advisories, and operational announcements from U.S. Cyber Command. Includes joint cybersecurity advisories, malware disclosure announcements, defensive cyber operations public st
  name: USCYBERCOM News and Advisories
  slug: uscybercom-news-media
artifact_total: 31
common:
- group: commercial
  href: https://artifacts.apis.io/us-cyber-command/plans/us-cyber-command-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-cyber-command-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-cyber-command/rate-limits/us-cyber-command-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-cyber-command-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-cyber-command/finops/us-cyber-command-finops.yml
  title: ''
  type: FinOps
  url: finops/us-cyber-command-finops.yml
- group: auth
  href: https://artifacts.apis.io/us-cyber-command/security/us-cyber-command-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-cyber-command-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USCYBERCOM
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-states-cyber-command
- group: company
  title: ''
  type: Website
  url: https://www.cybercom.mil/
- group: docs
  title: News and Advisories
  type: Documentation
  url: https://www.cybercom.mil/Media/News/
- group: operate
  title: Contact USCYBERCOM
  type: Contact
  url: https://www.cybercom.mil/About/Contact/
- group: design
  title: US Cyber Command Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/us-cyber-command/refs/heads/main/vocabulary/us-cyber-command-vocabulary.yml
- group: design
  title: US Cyber Command JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/us-cyber-command/refs/heads/main/json-ld/us-cyber-command-context.jsonld
created: '2024-12-25'
description: US Cyber Command (USCYBERCOM) is a Unified Combatant Command of the United States Armed Forces responsible for directing, synchronizing, and coordinating cyberspace operations. It defends Department of Defense information networks and prepares to conduct full spectrum military cyberspace operations to ensure freedom of action in cyberspace and deny the same to adversaries. USCYBERCOM's Cyber National Mission Force (CNMF) publicly shares unclassified malware samples attributed to state-sponsored threat actors via VirusTotal, contributing to the global cybersecurity community's threat intelligence capabilities. USCYBERCOM also collaborates with CISA, NSA, and allied nations on joint cybersecurity advisories and threat disclosures.
examples:
- key_count: 12
  name: Uscybercom Advisory Example
  slug: uscybercom-advisory-example
- key_count: 13
  name: Uscybercom Malware Sample Example
  slug: uscybercom-malware-sample-example
- key_count: 11
  name: Uscybercom Threat Actor Example
  slug: uscybercom-threat-actor-example
features:
- description: The Cyber National Mission Force (CNMF) shares unclassified malware samples on VirusTotal (CYBERCOM_Malware_Alert) attributed to state-sponsored threat actors from Russia, Iran, North Korea, and other adversaries.
  name: CNMF Malware Sharing Program
- description: USCYBERCOM publishes joint cybersecurity advisories with CISA, NSA, FBI, and allied nation cybersecurity agencies on active threats and recommended mitigations.
  name: Joint Cybersecurity Advisories
- description: USCYBERCOM conducts defensive cyber operations to detect and respond to malicious cyber activity targeting U.S. and partner networks, sharing findings through public disclosures.
  name: Defensive Cyber Operations
- description: Published guidance identifying high-priority cybersecurity challenge problems for industry, academia, and government collaboration to advance national cyber defense capabilities.
  name: Cyber Command Challenge Problems
- description: At partner nation invitation, USCYBERCOM deploys hunt forward teams to identify malicious cyber activity on allied networks, with findings sometimes shared publicly via VirusTotal.
  name: Hunt Forward Operations
finops:
- has_sources: false
  method: generated
  name: US Cyber Command Finops
  primary_unit: request
  service_category: API
  slug: us-cyber-command-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-cyber-command.png
integrations:
- description: CNMF publishes malware samples to VirusTotal via the CYBERCOM_Malware_Alert account for public analysis and sharing.
  name: VirusTotal
- description: USCYBERCOM collaborates with CISA on joint cybersecurity advisories, malware disclosures, and critical infrastructure defense.
  name: CISA (Cybersecurity and Infrastructure Security Agency)
- description: USCYBERCOM and NSA coordinate on threat intelligence sharing and jointly author cybersecurity advisories on nation-state threats.
  name: NSA Cybersecurity Directorate
- description: USCYBERCOM partners with UK NCSC, Canadian CCCS, Australian ACSC, and New Zealand NCSC for joint threat intelligence and advisory publications.
  name: Five Eyes Alliance
json_schemas:
- name: CybersecurityAdvisory
  property_count: 12
  slug: uscybercom-advisory
- name: MalwareSample
  property_count: 13
  slug: uscybercom-malware-sample
- name: ThreatActor
  property_count: 11
  slug: uscybercom-threat-actor
json_structures:
- name: Uscybercom Advisory Structure
  property_count: 12
  slug: uscybercom-advisory-structure
- name: Uscybercom Malware Sample Structure
  property_count: 13
  slug: uscybercom-malware-sample-structure
- name: Uscybercom Threat Actor Structure
  property_count: 11
  slug: uscybercom-threat-actor-structure
jsonld:
- class_count: 6
  name: Us Cyber Command Context
  property_count: 29
  slug: us-cyber-command-context
layout: provider
modified: '2026-05-03'
name: US Cyber Command
nav: Providers
network: true
overview: 'US Cyber Command is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Federal Government, Military, Threat Intelligence, and Defense.


  The US Cyber Command catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  US Cyber Command''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: US Cyber Command Plans Pricing
  plan_count: 3
  slug: us-cyber-command-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: US Cyber Command Rate Limits
  slug: us-cyber-command-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Cyber Command — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: us-cyber-command-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 31.7
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-cyber-command/us-cyber-command-2026-06-20T200614.png
security:
- kind: domain-security
  name: US Cyber Command Domain Security
  slug: us-cyber-command-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-cyber-command
tags:
- Cybersecurity
- Federal Government
- Military
- Threat Intelligence
- Defense
use_cases:
- description: Security analysts and threat hunters use CNMF VirusTotal uploads to identify and analyze state-sponsored malware, updating detection rules and IOC databases.
  name: Threat Intelligence Enrichment
- description: Security researchers analyze USCYBERCOM-disclosed malware samples to understand adversary TTPs, develop detection signatures, and support attribution analysis.
  name: Malware Analysis and Attribution
- description: Organizations and security teams track USCYBERCOM joint advisories to understand active threats and implement recommended mitigations.
  name: Cybersecurity Advisory Tracking
- description: Security tool developers use CNMF malware samples to test and improve detection capabilities, antivirus signatures, and threat hunting tools.
  name: Defensive Tool Development
- description: Government agencies and critical infrastructure operators monitor USCYBERCOM disclosures for nation-state threat indicators relevant to their networks.
  name: Government Threat Awareness
website: https://www.cybercom.mil/
---
